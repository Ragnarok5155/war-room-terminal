"""Pruebas de la comparación entre la mediana de la Fed y los contratos de fin de año."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from build import fed_fin_anio, fed_vs_mercado, rango_fed  # noqa: E402

K = {"contrato": "kxfedfundsyear-28jan01", "volumen_usd": 5, "opciones": [
    {"tipo": "arriba", "umbral": 4.5, "prob": 62}, {"tipo": "arriba", "umbral": 4.75, "prob": 28}]}
P = {"contrato": "what-will-the-fed-rate-be-at-the-end-of-2027", "volumen_usd": 3, "opciones": [
    {"tipo": "abajo", "umbral": 4.5, "prob": 60}, {"tipo": "rango", "lo": 4.75, "hi": 4.75, "prob": 30},
    {"tipo": "arriba", "umbral": 5, "prob": 30}]}
PROY = {"medianas": {"2026": 4.1, "2027": 4.6}}


class FedMercado(unittest.TestCase):
    def test_rango_desde_punto_medio(self):
        self.assertEqual([rango_fed(x) for x in (4.1, 4.6, 3.9, 3.4, 4.5)],
                         [(4.0, 4.25), (4.5, 4.75), (3.75, 4.0), (3.25, 3.5), None])

    def test_reparto(self):
        r = fed_vs_mercado(PROY, fed_fin_anio([K, P]))
        self.assertEqual((r["anio"], r["rango"]), (2027, [4.5, 4.75]))
        self.assertEqual(r["k"], {"debajo": 38, "en": 34, "encima": 28, "vol": 5})
        self.assertEqual(r["p"], {"debajo": 50.0, "en": 25.0, "encima": 25.0, "vol": 3})

    def test_sin_escalon_o_incoherente_no_publica(self):
        self.assertIsNone(fed_vs_mercado(PROY, fed_fin_anio([{**K, "opciones": K["opciones"][:1]}])))
        mal = {**K, "opciones": [{"tipo": "arriba", "umbral": 4.5, "prob": 20}, {"tipo": "arriba", "umbral": 4.75, "prob": 28}]}
        self.assertIsNone(fed_vs_mercado(PROY, fed_fin_anio([mal])))
        self.assertIsNone(fed_vs_mercado(PROY, fed_fin_anio(None)))


if __name__ == "__main__":
    unittest.main()
