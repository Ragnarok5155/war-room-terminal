"""Casos críticos del contrato de publicaciones."""
import unittest

from releases import earnings_intelligence, macro_releases, historial_observado


class ReleasesTest(unittest.TestCase):
    def test_historial_observado_etiqueta_cambios_sin_mutar_fuente(self):
        primero = {"fecha_ny": "2026-12-15", "pais": "EE. UU.", "evento": "CPI",
                   "momento_utc": "2026-12-15T13:30:00Z", "ordinal": 0,
                   "publicado": "3.1%", "fuente": "Nasdaq (tercero)"}
        otro = {**primero, "ordinal": 1, "publicado": "0.2%"}
        capturas = [primero, otro, {**primero, "publicado": "3.2%"}]
        result = historial_observado(capturas)
        self.assertEqual([x["estado_observacion"] for x in result],
                         ["Primera observación", "Primera observación", "Cambio observado"])
        self.assertNotIn("estado_observacion", primero)

    def test_macro_comparable_and_unavailable(self):
        cal = {"generado_utc": "2026-12-14T22:00:00Z", "publicados": [
            {"evento": "CPI", "publicado": "3.1%", "consenso": "2.8%", "anterior": "2.7%"},
            {"evento": "NFP", "publicado": "185K", "consenso": "150K"},
            {"evento": "Retail", "publicado": "-0.4%", "consenso": "0.0%"},
            {"evento": "Unicode minus", "publicado": "\u22120.4%", "consenso": "0.2%"},
            {"evento": "Rate", "publicado": "<1.50%", "consenso": "1.50%"},
            {"evento": "Sin consenso", "publicado": "2%", "consenso": ""},
            {"evento": "NFP", "publicado": "185,000", "consenso": "150,000"},
            {"evento": "CPI", "repetido": True, "publicado": "3.1%", "consenso": "2.8%"},
            {"evento": "CPI", "repetido": True, "variante": "m/m",
             "publicado": "0.3%", "consenso": "0.2%"},
        ]}
        a, b, c, u, d, e, n, ambiguous, identified = macro_releases(cal)
        self.assertAlmostEqual(a["sorpresa"], 0.3)
        self.assertEqual(a["unidad_sorpresa"], "pp")
        self.assertEqual(a["sorpresa_pct"], 10.71)
        self.assertEqual(b["sorpresa"], 35000)
        self.assertIsNone(c["sorpresa_pct"])
        self.assertAlmostEqual(u["sorpresa"], -0.6)
        self.assertIsNone(d["sorpresa"])
        self.assertIsNone(e["sorpresa"])
        self.assertEqual(n["sorpresa"], 35000)
        self.assertIsNone(ambiguous["sorpresa"])
        self.assertEqual(ambiguous["verificacion"], "PENDIENTE_VARIANTE")
        self.assertAlmostEqual(identified["sorpresa"], 0.1)
        self.assertTrue(all(x["z_sorpresa"] is None for x in (a, b, c, d, e, n, ambiguous, identified)))

    def test_earnings_provenance_remains_pending(self):
        res = {"generado_utc": "2026-12-14T22:00:00Z", "publicados": [
            {"fecha": "2026-12-14", "filas": [{"simbolos": "ORCL", "eps_publicado": None,
                                              "eps_consenso": 1.56, "sorpresa_pct": None}]}
        ]}
        row = earnings_intelligence(res)[0]
        self.assertIsNone(row["eps_publicado"])
        self.assertIsNone(row["ingresos_publicados"])
        self.assertEqual(row["verificacion"], "PENDIENTE_SEC")
        self.assertEqual(row["fuente_eps"], "Nasdaq (tercero)")

    def test_bls_cpi_requires_exact_variant_period_and_value(self):
        base = {"fecha_ny": "2026-12-15", "hora_ba": "15/12 10:30",
                "pais": "EE. UU.", "evento": "CPI", "variante": "a/a",
                "repetido": True, "publicado": "3.1%", "consenso": "2.8%"}
        arb = {"evento": "CPI (a/a)", "nasdaq": "3.1%", "bls": 3.1,
               "periodo_bls": "2026-11", "veredicto": "OK"}
        verified = macro_releases({"publicados": [base], "arbitro_bls": [arb]})[0]
        self.assertEqual(verified["verificacion"], "COTEJADO_BLS")
        self.assertEqual(verified["publicado_oficial"], 3.1)
        self.assertEqual(verified["periodo_observacion"], "2026-11")
        self.assertEqual(verified["fuente_primaria_url"],
                         "https://api.bls.gov/publicAPI/v1/timeseries/data/CUUR0000SA0")
        for change in ({"periodo_bls": "2026-10"}, {"veredicto": "DISCREPANCIA: gana BLS"},
                       {"nasdaq": "2.9%"}, {"evento": "CPI (m/m)"}):
            altered = {**arb, **change}
            pending = macro_releases({"publicados": [base], "arbitro_bls": [altered]})[0]
            self.assertEqual(pending["verificacion"], "PENDIENTE_FUENTE_PRIMARIA")
            self.assertIsNone(pending["publicado_oficial"])
        duplicate = macro_releases({"publicados": [base, dict(base)], "arbitro_bls": [arb]})
        self.assertTrue(all(x["verificacion"] == "PENDIENTE_FUENTE_PRIMARIA" for x in duplicate))

    def test_no_publicar_actual_de_evento_futuro(self):
        cal = {"generado_utc": "2026-12-15T11:00:00+00:00", "publicados": [
            {"evento": "Subasta", "momento_utc": "2026-12-15T16:30:00+00:00",
             "publicado": "4.2%", "consenso": "4.1%"},
            {"evento": "Dato pasado", "momento_utc": "2026-12-15T10:30:00+00:00",
             "publicado": "3.1%", "consenso": "3.0%"}]}
        self.assertEqual([x["evento"] for x in macro_releases(cal)], ["Dato pasado"])

    def test_bls_empleo_exige_variante_periodo_y_escala(self):
        base = {"fecha_ny": "2026-12-15", "pais": "EE. UU.",
                "evento": "Nonfarm Payrolls", "variante": "cambio (K)",
                "publicado": "185K", "consenso": "150K"}
        arb = {"evento": "Nonfarm Payrolls (cambio (K))", "periodo_bls": "2026-11",
               "nasdaq": "185K", "bls": 185, "veredicto": "OK"}
        r = macro_releases({"publicados": [base], "arbitro_bls": [arb]})[0]
        self.assertEqual(r["verificacion"], "COTEJADO_BLS")
        self.assertEqual(r["publicado_oficial"], 185)
        self.assertEqual(r["fuente_primaria_url"],
                         "https://api.bls.gov/publicAPI/v1/timeseries/data/CES0000000001")
        for change in ({"variante": None}, {"publicado": "186K"}):
            self.assertNotEqual(macro_releases({"publicados": [{**base, **change}],
                                                 "arbitro_bls": [arb]})[0]["verificacion"], "COTEJADO_BLS")
        unemployment = {"fecha_ny": "2026-12-15", "pais": "EE. UU.",
                        "evento": "Unemployment Rate", "variante": "nivel",
                        "publicado": "4.3%", "consenso": "4.2%"}
        uarb = {"evento": "Unemployment Rate (nivel)", "periodo_bls": "2026-11",
                "nasdaq": "4.3%", "bls": 4.3, "veredicto": "OK"}
        u = macro_releases({"publicados": [unemployment], "arbitro_bls": [uarb]})[0]
        self.assertEqual(u["verificacion"], "COTEJADO_BLS")
        self.assertEqual(u["fuente_primaria_url"],
                         "https://api.bls.gov/publicAPI/v1/timeseries/data/LNS14000000")

    def test_preconsenso_cpi_solo_hora_variante_y_fuente_exactas(self):
        row = {"evento": "CPI", "pais": "EE. UU.", "variante": "a/a",
               "fecha_ny": "2026-12-15", "momento_utc": "2026-12-15T13:30:00+00:00",
               "publicado": "3.1%", "consenso": "3.0%"}
        capture = {"evento": "CPI y/y", "pais": "USD", "fecha_ny": "2026-12-15",
                   "momento_utc": row["momento_utc"], "consenso": "2.8%",
                   "capturado_utc": "2026-12-15T12:00:00+00:00",
                   "fuente": "ForexFactory (tercero)"}
        arb = {"evento": "CPI (a/a)", "nasdaq": "3.1%", "bls": 3.1,
               "periodo_bls": "2026-11", "veredicto": "OK"}
        cal = {"generado_utc": "2026-12-15T14:00:00+00:00", "publicados": [row],
               "arbitro_bls": [arb], "consensos_prepublicacion": [capture]}
        result = macro_releases(cal)[0]
        self.assertEqual(result["consenso_prepublicacion"], "2.8%")
        self.assertAlmostEqual(result["sorpresa_prepublicacion"], 0.3)
        cal["consensos_prepublicacion"] += [{**capture, "evento": "CPI m/m"},
                                             {**capture, "capturado_utc": "2026-12-15T14:01:00+00:00"}]
        self.assertEqual(len(macro_releases(cal)[0]["historial_consensos_prepublicacion"]), 1)
        cal["consensos_prepublicacion"] = [{**capture, "consenso": "2.9%",
                                              "capturado_utc": "2026-12-15T13:00:00+00:00"}, capture]
        result = macro_releases(cal)[0]
        self.assertEqual(len(result["historial_consensos_prepublicacion"]), 2)
        self.assertEqual(result["consenso_prepublicacion"], "2.9%")
        cal["consensos_prepublicacion"].append({**capture, "consenso": "2.7%",
                                                 "capturado_utc": "2026-12-15T13:00:00+00:00"})
        self.assertIsNone(macro_releases(cal)[0]["consenso_prepublicacion"])

    def test_preconsenso_empleo_y_veredicto_condicional(self):
        row = {"fecha_ny": "2026-12-15", "pais": "EE. UU.", "evento": "Nonfarm Payrolls",
               "variante": "cambio (K)", "momento_utc": "2026-12-15T13:30:00Z",
               "publicado": "185K", "consenso": "150K"}
        arb = {"evento": "Nonfarm Payrolls (cambio (K))", "periodo_bls": "2026-11",
               "nasdaq": "185K", "bls": 185, "veredicto": "OK"}
        pre = {"fecha_ny": row["fecha_ny"], "pais": row["pais"], "evento": row["evento"],
               "momento_utc": row["momento_utc"], "ordinal": 0,
               "consenso": "150K", "capturado_utc": "2026-12-15T12:00:00Z",
               "fuente": "Nasdaq (tercero)"}
        cal = {"publicados": [row], "arbitro_bls": [arb], "consensos_prepublicacion": [pre]}
        r = macro_releases(cal, "SLOWDOWN")[0]
        self.assertEqual(r["consenso_prepublicacion"], "150K")
        self.assertEqual(r["sorpresa_prepublicacion"], 35000)
        self.assertEqual(r["veredicto"], "favorable")
        self.assertEqual(r["tipo_veredicto"], "HEURISTICO_CONDICIONAL_V1")
        self.assertIsNone(macro_releases(cal, "NEUTRAL")[0]["veredicto"])
        cal["consensos_prepublicacion"] = [{**pre, "capturado_utc": "2026-12-15T13:31:00Z"}]
        self.assertIsNone(macro_releases(cal, "SLOWDOWN")[0]["veredicto"])

    def test_earnings_sec_separado_de_sorpresa_nasdaq(self):
        result = {"generado_utc": "2026-12-15T17:00:00Z", "publicados": [{"fecha": "2026-12-14",
                  "filas": [{"empresa": "Ejemplo", "simbolos": "TEST", "fecha": "2026-12-14",
                             "trimestre": "Sep/2026", "eps_publicado": 1.5,
                             "eps_consenso": 1.4, "sorpresa_pct": 7.14}]}]}
        sec = {"generado_utc": "2026-12-15T18:00:00Z", "filas": [{"ticker": "TEST",
               "fecha_resultado": "2026-12-14", "trimestre_nasdaq": "Sep/2026",
               "eps_diluido_gaap": 1.1, "ingresos_usd_gaap": 120000000,
               "accession": "0000000001-26-000001", "periodo_fin": "2026-09-30",
               "filing_url": "https://www.sec.gov/Archives/edgar/data/1/1/1-index.htm"}]}
        e = earnings_intelligence(result, sec)[0]
        self.assertEqual(e["eps_sorpresa_pct"], 7.14)
        self.assertEqual(e["eps_gaap_sec"], 1.1)
        self.assertEqual(e["ingresos_publicados"], 120000000)
        self.assertIsNone(e["ingresos_sorpresa_pct"])
        self.assertEqual(e["verificacion"], "SEC_XBRL_PERIODO_FILING_MATCH")
        sec["filas"][0]["trimestre_nasdaq"] = "Oct/2026"
        self.assertIsNone(earnings_intelligence(result, sec)[0]["ingresos_publicados"])


if __name__ == "__main__":
    unittest.main()
