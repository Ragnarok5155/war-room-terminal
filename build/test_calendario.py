import datetime as dt
import unittest

import calendario as c


def ff(evento, utc, pais="USD"):
    return {"fuente": "ForexFactory (tercero)", "evento": evento, "momento_utc": utc, "pais": pais,
            "fecha_ny": utc[:10], "consenso": "1%", "anterior": "2%"}


def fila(evento, hora, valor="1%", pais="United States"):
    return {"country": pais, "eventName": evento, "gmt": hora, "actual": valor, "consensus": "&nbsp;", "previous": " "}


class Corrimiento(unittest.TestCase):
    D = dt.date(2026, 12, 16)

    def test_detecta_dia_corrido(self):
        cap = {self.D: [fila("PPI", "08:30")]}
        self.assertEqual(c.corrimientos(cap, [ff("PPI m/m", "2026-12-15T13:30:00+00:00")]), {self.D: -1})

    def test_fuente_normal(self):
        cap = {self.D: [fila("Retail Sales", "08:30")]}
        self.assertEqual(c.corrimientos(cap, [ff("Retail Sales m/m", "2026-12-16T13:30:00+00:00")]), {self.D: 0})

    def test_hereda_y_descarta(self):
        s = self.D + dt.timedelta(days=1)
        cap = {self.D: [fila("PPI", "08:30")], s: [fila("Otro dato", "11:00")]}
        self.assertEqual(c.corrimientos(cap, [ff("PPI m/m", "2026-12-15T13:30:00+00:00")])[s], -1)
        cap = {self.D: [fila("PPI", "08:30"), fila("Retail Sales", "08:30")]}
        refs = [ff("PPI m/m", "2026-12-15T13:30:00+00:00"), ff("Retail Sales m/m", "2026-12-16T13:30:00+00:00")]
        self.assertIsNone(c.corrimientos(cap, refs)[self.D])

    def test_sin_referencia_no_publica(self):
        self.assertEqual(c.corrimientos({self.D: [fila("PPI", "08:30")]}, []), {self.D: None})

    def test_evento_viejo_o_corrido(self):
        hab = lambda a, b: (b - a).days
        self.assertFalse(c.fecha_confiable("2026-12-16", {self.D: -1}, dt.date(2026, 12, 17), hab))
        self.assertTrue(c.fecha_confiable("2026-12-16", {}, dt.date(2026, 12, 17), hab))
        self.assertFalse(c.fecha_confiable("2026-12-01", {}, dt.date(2026, 12, 17), hab))

    def test_feriado(self):
        dias = ["2026-12-24", "2026-12-28", "2026-12-29"]
        self.assertEqual(c.feriados(dias, dt.date(2026, 12, 23)), ["2026-12-25"])


if __name__ == "__main__":
    unittest.main()
