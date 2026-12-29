import unittest
import sqlite3
from beauty import exemplo, atender, resumo


class Teste(unittest.TestCase):
    def setUp(self):
        self.db = exemplo()
        self.addCleanup(self.db.close)

    def lancar(self, codigo="X", quantidade=1, valor=500):
        atender(self.db, codigo, "2026-12-29", "Teste", valor, 120, "Kit", quantidade)

    def estoque(self):
        return self.db.execute("SELECT unidades FROM estoque").fetchone()[0]

    def test_centavos(self):
        self.assertEqual(resumo(self.db)[0], ("2026-12-28", 10000, 1860, 8140))

    def test_duplicado(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.lancar("1")
        self.assertEqual(self.estoque(), 4)

    def test_insuficiente(self):
        antes = resumo(self.db)
        with self.assertRaises(ValueError):
            self.lancar(quantidade=5)
        self.assertEqual(resumo(self.db), antes)

    def test_limite(self):
        self.assertTrue(self.db.execute("SELECT * FROM reposicao").fetchall())
        self.db.execute("UPDATE estoque SET unidades=5")
        self.assertFalse(self.db.execute("SELECT * FROM reposicao").fetchall())

    def test_valores(self):
        for valor in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                self.lancar(valor=valor)
