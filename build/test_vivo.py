"""Pruebas de la ventana de 12 meses."""
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import vivo  # noqa: E402


def dias(a, n):
    a = dt.date.fromisoformat(a)
    return [(a + dt.timedelta(days=i)).isoformat() for i in range(n)]


class Vivo(unittest.TestCase):
    def test_la_ventana_se_corre_con_el_corte(self):
        d = {f: float(i) for i, f in enumerate(dias("2025-01-01", 820))}
        for corte, primero in (("2026-12-31", "2026-01-01"), ("2027-03-15", "2026-03-16")):
            base, filas = vivo.armar(d, corte)
            self.assertEqual((filas[0][0], filas[-1][0], len(filas)), (primero, corte, 365))
            self.assertEqual(base, filas[0][1] - 1)
            self.assertAlmostEqual(filas[-1][2], filas[-1][1] - 182)

    def test_completa_solo_los_dias_que_faltan(self):
        ses = {"2027-01-04": 50.0, "2027-01-05": 51.0, "2027-01-06": 49.0}
        r = vivo.completar({"2027-01-04": 1000.0}, ses, True)
        self.assertEqual(r, {"2027-01-04": 1000.0, "2027-01-05": 1020.0, "2027-01-06": 980.0})
        self.assertEqual(vivo.completar({"2027-01-05": 7.0}, ses, False), {"2027-01-05": 7.0, "2027-01-06": 49.0})

    def test_no_tapa_un_hueco_largo_ni_encadena_sin_ancla(self):
        self.assertEqual(vivo.completar({"2026-12-01": 5.0}, {"2027-01-05": 51.0}, False), {"2026-12-01": 5.0})
        self.assertEqual(vivo.completar({"2027-01-04": 5.0}, {"2027-01-05": 51.0}, True), {"2027-01-04": 5.0})

    def test_sin_historia_no_aparece(self):
        self.assertIsNone(vivo.armar({"2026-12-30": 1.0}, "2026-12-31"))


if __name__ == "__main__":
    unittest.main()
