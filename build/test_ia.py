"""Pruebas de la versión para IA."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402


class VersionIA(unittest.TestCase):
    def test_orden_sin_perder_secciones(self):
        t = "# Título\n\nCabecera\n\n## Watchlist completa\n\na\n\n## Otra nueva\n\nb\n\n## Lectura del día\n\n### Resumen\n\nc\n\n## Informe anual 2026\n\nd"
        r = build._ordenar_ia(t)
        tit = [x[3:] for x in r.split("\n") if x.startswith("## ")]
        self.assertEqual(tit, ["Lectura del día", "Otra nueva", "Watchlist completa", "Informe anual 2026"])
        self.assertTrue(r.startswith("# Título\n\nCabecera\n\n**Secciones"))
        for x in ("\na\n", "\nb\n", "### Resumen\n\nc", "\n\nd"):
            self.assertIn(x, r)

    def test_flujos_sin_repetir_rueda(self):
        d = {"hist": {"cg": {"etf_ultimo_dia": ["2026-12-28", "2026-12-28", "2026-12-29", "2026-12-30", None],
                             "etf_flujo_ultimo_dia_btc": [5, 10, -3, 2, 9]}}}
        self.assertIn("neto de +9 BTC en 3 ruedas", "\n".join(build._etf_ia(d)))

    def test_semaforo_cuenta_dias(self):
        s = "\n".join(build._regimen_ia({"doce": {"sem": [["2026-12-01", "2026-12-10", "amarillo"], ["2026-12-11", "2026-12-31", "rojo"]]}}))
        self.assertIn("En rojo desde el 11/12 (21 días)", s)
        self.assertIn("21 de 31 días", s)


if __name__ == "__main__":
    unittest.main()
