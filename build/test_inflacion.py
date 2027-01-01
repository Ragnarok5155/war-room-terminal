"""Pruebas de la lectura de inflación por grupo."""
import datetime as dt
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402

CAB = "mes,total,nucleo,energia,alimentos,bienes,vivienda,otros_servicios\n"


class Inflacion(unittest.TestCase):
    def leer(self, filas, corte):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.csv")
            with open(p, "w", encoding="utf-8") as f:
                f.write(CAB + "".join(filas))
            return build.parse_inflacion(p, dt.date.fromisoformat(corte))

    def test_sesenta_meses_y_orden_de_los_grupos(self):
        m = [f"{a}-{n:02d},3,2,1,2,3,4,5\n" for a in range(2020, 2027) for n in range(1, 13)][:-1]
        r = self.leer(m, "2026-12-31")
        self.assertEqual((len(r["filas"]), r["filas"][0][0], r["obs"]), (60, "2021-12", "2026-11"))
        self.assertEqual(r["filas"][-1][1:], [3, 2, 4, 5, 2, 3, 1])   # total, núcleo, vivienda, otros, alimentos, bienes, energía

    def test_frescura_mensual(self):
        f = ["2026-11,3,,1,2,3,4,5\n"]
        self.assertEqual(self.leer(f, "2027-01-12")["fresh"]["estado"], "OK")
        self.assertEqual(self.leer(f, "2027-02-01")["fresh"]["estado"], "ATRASADO")
        self.assertIsNone(self.leer(f, "2027-01-12")["filas"][0][2])

    def test_diciembre_y_archivo_ausente(self):
        self.assertEqual(self.leer(["2026-12,3,2,1,2,3,4,5\n"], "2027-01-15")["fresh"]["obs"], "2026-12-31")
        self.assertIsNone(build.parse_inflacion("/no/existe.csv", dt.date(2027, 1, 1)))


if __name__ == "__main__":
    unittest.main()
