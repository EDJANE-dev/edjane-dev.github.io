"""Demonstração local com dados fictícios. Valores em centavos."""
import csv
import sqlite3
from datetime import date
from pathlib import Path


def abrir(caminho=":memory:"):
    db = sqlite3.connect(caminho)
    db.executescript("""
    CREATE TABLE IF NOT EXISTS estoque(
        item TEXT PRIMARY KEY, unidades INTEGER NOT NULL CHECK(unidades>=0),
        minimo INTEGER NOT NULL CHECK(minimo>=0));
    CREATE TABLE IF NOT EXISTS caixa(
        codigo TEXT PRIMARY KEY, dia TEXT NOT NULL, servico TEXT NOT NULL,
        receita INTEGER NOT NULL, custo INTEGER NOT NULL);
    CREATE VIEW IF NOT EXISTS reposicao AS
        SELECT * FROM estoque WHERE unidades < minimo;
    """)
    return db


def atender(db, codigo, dia, servico, receita, custo, item, quantidade=1):
    if any(type(n) is not int or n < 0 for n in (receita, custo, quantidade)) or not quantidade:
        raise ValueError("Use centavos inteiros e uma quantidade positiva.")
    if not all(s.strip() for s in (codigo, servico, item)):
        raise ValueError("Preencha código, serviço e material.")
    with db:
        baixa = db.execute("""UPDATE estoque SET unidades=unidades-?
                            WHERE item=? AND unidades>=?""", (quantidade, item, quantidade))
        if baixa.rowcount != 1:
            raise ValueError("Material ausente ou insuficiente.")
        db.execute("INSERT INTO caixa VALUES(?,?,?,?,?)",
                   (codigo.strip(), date.fromisoformat(dia).isoformat(), servico, receita, custo))


def resumo(db):
    return db.execute("""SELECT dia, SUM(receita), SUM(custo), SUM(receita-custo)
                        FROM caixa GROUP BY dia ORDER BY dia""").fetchall()


def exemplo():
    db = abrir()
    with db:
        db.execute("INSERT INTO estoque VALUES('Kit',7,5)")
    for i, (dia, servico, valor, custo) in enumerate([
        ("2026-12-28", "Manicure", 4500, 850),
        ("2026-12-28", "Pedicure", 5500, 1010),
        ("2026-12-29", "Manicure", 4500, 850)
    ]):
        atender(db, str(i), dia, servico, valor, custo, "Kit")
    return db


if __name__ == "__main__":
    db = exemplo()
    print("Dia, receita, custo direto e saldo em centavos", resumo(db))
    print("Reposição", db.execute("SELECT * FROM reposicao").fetchall())
    with Path("atendimentos.csv").open("w", encoding="utf-8", newline="") as arquivo:
        saida = csv.writer(arquivo, delimiter=";", lineterminator="\n")
        saida.writerow(["codigo", "dia", "servico", "receita_cent", "custo_cent"])
        saida.writerows(db.execute("SELECT * FROM caixa ORDER BY codigo"))
