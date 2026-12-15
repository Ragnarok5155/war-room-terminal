"""Casos críticos del contrato de publicaciones."""
import unittest

from releases import earnings_intelligence, macro_releases


class ReleasesTest(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
