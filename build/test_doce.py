"""Pruebas de las lecturas de 12 meses."""
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import doce  # noqa: E402

F = [(dt.date(2026, 1, 1) + dt.timedelta(days=i)).isoformat() for i in range(200)]


class Doce(unittest.TestCase):
    def setUp(self):
        self.s = [(f, 100.0 + (i % 2)) for i, f in enumerate(F)]

    def test_rango(self):
        r = doce._rango(self.s)
        self.assertEqual((r["mn"], r["mx"], r["n"]), (100.0, 101.0, 200))

    def test_el_mayor_movimiento_cuenta_una_vez(self):
        r = doce._raro("VIX", self.s, {"chg": -9.0}, F[-1])
        self.assertEqual((r["veces"], r["dias"], sum(r["b"]), r["i"]), (1, 199, 199, 0))

    def test_sin_dato_o_sin_historia_no_aparece(self):
        self.assertIsNone(doce._raro("VIX", self.s, {"chg": None}, F[-1]))
        self.assertIsNone(doce._raro("VIX", self.s[-50:], {"chg": 1.0}, F[-1]))

    def test_semaforo_continua_despues_del_anio(self):
        a = {"semaforo": [["2026-01-01", "2026-05-27", None], ["2026-05-28", "2026-12-31", "rojo"]]}
        H = {"fechas": ["2026-12-31", "2027-01-04", "2027-01-05", "2027-01-06"],
             "sem": [{"color": "rojo"}, {"color": "rojo"}, None, {"color": "amarillo"}]}
        self.assertEqual(doce.semaforo(a, H), [["2026-05-28", "2027-01-05", "rojo"], ["2027-01-06", "2027-01-06", "amarillo"]])


if __name__ == "__main__":
    unittest.main()
