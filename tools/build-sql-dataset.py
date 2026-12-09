#!/usr/bin/env python3
"""Gera CodeQuest/Content/sql/schema.sql - o dataset sintetico dos exercicios SQL.

O judge corre num ficheiro SQLite :memory:, sem servidor: o dataset tem de ser
deterministico para que a saida esperada de cada exercicio nao mude entre
maquinas. Tudo aqui sai de listas fixas e de um seeded random(), por isso
regenerar produz o ficheiro identico.

O dataset cresceu a partir do original (customers/orders) e manteve as linhas
antigas: os exercicios fw-pg-1..5 continuam a correr, apenas com saidas
recalculadas sobre mais dados. O que foi acrescentado:

- customers.email          (NULL = cliente sem email registado)
- orders.order_date        (YYYY-MM-DD, datas de 2024)
- categories, products, order_items  (joins de 3 e 4 tabelas)

Uso:  python tools/build-sql-dataset.py [--dry-run]
"""

from __future__ import annotations

import argparse
import random
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "CodeQuest" / "Content" / "sql" / "schema.sql"

SEED = 20241209

CATEGORIES = [
    (1, "Hardware"),
    (2, "Peripherals"),
    (3, "Storage"),
    (4, "Displays"),
    (5, "Audio"),
    (6, "Networking"),
    (7, "Accessories"),
]

PRODUCTS = [
    (1, "Keyboard MK-100", 2, 45),
    (2, "Mouse Pro", 2, 35),
    (3, "Mouse Pad XL", 2, 12),
    (4, 'Monitor 24"', 4, 145),
    (5, 'Monitor 27" QHD', 4, 260),
    (6, "USB Hub 4-port", 2, 22),
    (7, "SSD 500GB", 3, 70),
    (8, "SSD 1TB", 3, 125),
    (9, "HDD 2TB", 3, 85),
    (10, "NVMe Enclosure", 3, 30),
    (11, "Headphones WH-500", 5, 60),
    (12, "Earbuds Air", 5, 40),
    (13, "USB Microphone", 5, 55),
    (14, "Router AX1500", 6, 75),
    (15, "Switch 8-port", 6, 45),
    (16, "Cable Cat6 2m", 6, 9),
    (17, "Webcam 1080p", 2, 50),
    (18, "Laptop Stand", 7, 28),
    (19, "Desk Lamp", 7, 33),
    (20, 'Backpack 15"', 7, 48),
    (21, "Thunderbolt Dock", 2, 190),
    (22, "Speaker 2.0", 5, 65),
    (23, "USB-C Adapter", 7, 15),
    (24, "Surge Protector", 7, 25),
]

# os itens so saem dos produtos 1..20: 21..24 ficam sem encomendas, para o
# exercicio "produtos nunca encomendados" ter resposta nao vazia
ORDER_ITEM_PRODUCTS = 20

# clientes: os seis originais, com email, mais quatro novos (dois sem email,
# um deles sem encomendas - alimenta o "nunca encomendou")
CUSTOMERS = [
    (1, "Ada", "Lisbon", "ada@example.pt"),
    (2, "Bruno", "Porto", "bruno@example.pt"),
    (3, "Carla", "Lisbon", "carla@example.pt"),
    (4, "Diego", "Braga", None),
    (5, "Elena", "Porto", None),
    (6, "Fabio", "Lisbon", "fabio@example.pt"),
    (7, "Gustavo", "Faro", None),
    (8, "Helena", "Coimbra", "helena@example.pt"),
    (9, "Igor", "Braga", "igor@example.pt"),
    (10, "Joana", "Lisbon", None),
]

# as dez encomendas originais, com datas acrescentadas no inicio de 2024
ORIGINAL_ORDERS = [
    (1, 1, 120, "paid", date(2024, 1, 2)),
    (2, 1, 80, "paid", date(2024, 1, 5)),
    (3, 2, 45, "pending", date(2024, 1, 8)),
    (4, 3, 200, "paid", date(2024, 1, 12)),
    (5, 3, 30, "cancelled", date(2024, 1, 15)),
    (6, 4, 75, "paid", date(2024, 1, 19)),
    (7, 5, 60, "pending", date(2024, 1, 22)),
    (8, 5, 90, "paid", date(2024, 1, 26)),
    (9, 6, 15, "pending", date(2024, 2, 1)),
    (10, 2, 110, "paid", date(2024, 2, 6)),
]

EXTRA_ORDERS = 30
STATUSES = ["paid", "paid", "paid", "pending", "cancelled"]
# o Gustavo (id 7) fica de fora: e o cliente sem encomendas do fw-pg-5
BUYER_CYCLE = [1, 2, 3, 4, 5, 6, 8, 9, 10]


def build_orders(rng: random.Random) -> list[tuple]:
    """Devolve as 40 encomendas: as 10 originais mais 30 sinteticas."""
    orders = list(ORIGINAL_ORDERS)
    start = date(2024, 3, 4)
    for index in range(EXTRA_ORDERS):
        oid = 11 + index
        customer = BUYER_CYCLE[index % len(BUYER_CYCLE)]
        amount = rng.randrange(3, 85) * 5  # 15..420, passo de 5
        status = STATUSES[rng.randrange(len(STATUSES))]
        day = start + timedelta(days=index * 6 + rng.randrange(0, 5))
        orders.append((oid, customer, amount, status, day))
    return orders


def build_order_items(rng: random.Random, orders: list[tuple]) -> list[tuple]:
    """Um a quatro itens por encomenda, dos produtos 1..20."""
    items = []
    next_id = 1
    for order in orders:
        for _ in range(rng.randrange(1, 5)):
            items.append((next_id, order[0], rng.randrange(1, ORDER_ITEM_PRODUCTS + 1),
                          rng.randrange(1, 4)))
            next_id += 1
    return items


def sql_value(value) -> str:
    if value is None:
        return "NULL"
    if isinstance(value, date):
        value = value.isoformat()
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    return str(value)


def rows(values: list[tuple], indent: str = "    ") -> str:
    body = ",\n".join(indent + "(" + ", ".join(sql_value(v) for v in row) + ")" for row in values)
    return body


def build_sql(customers, orders, items) -> str:
    text = f"""-- Dataseto sintetico e deterministico para os exercicios de SQL.
-- Corre num ficheiro :memory: antes de cada consulta do utilizador.
-- Regenerado por tools/build-sql-dataset.py (seed {SEED}) - nao editar a mao:
-- as saidas esperadas dos exercicios derivam destas linhas.
--
-- Convencoes: datas em YYYY-MM-DD (texto ISO, compara directamente),
-- email NULL significa cliente sem email registado, order_items liga cada
-- encomenda aos produtos comprados (quantity x precio da a receita).
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    email TEXT
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    amount INTEGER NOT NULL,
    status TEXT NOT NULL,
    order_date TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    price INTEGER NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO customers (id, name, city, email) VALUES
{rows(customers)};

INSERT INTO orders (id, customer_id, amount, status, order_date) VALUES
{rows(orders)};

INSERT INTO categories (id, name) VALUES
{rows(CATEGORIES)};

INSERT INTO products (id, name, category_id, price) VALUES
{rows(PRODUCTS)};

INSERT INTO order_items (id, order_id, product_id, quantity) VALUES
{rows(items)};
"""
    return text


def validate(sql: str, orders: list[tuple], items: list[tuple]) -> None:
    conn = sqlite3.connect(":memory:")
    conn.executescript(sql)
    counts = {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("customers", "orders", "categories", "products", "order_items")}
    # integridade referencial
    for table, column, parent in (("orders", "customer_id", "customers"),
                                  ("order_items", "order_id", "orders"),
                                  ("order_items", "product_id", "products"),
                                  ("products", "category_id", "categories")):
        orphans = conn.execute(
            f"SELECT COUNT(*) FROM {table} WHERE {column} NOT IN (SELECT id FROM {parent})"
        ).fetchone()[0]
        if orphans:
            raise SystemExit(f"{table}.{column} tem {orphans} orfaos")
    # garantias dos exercicios: produtos sem encomendas e clientes sem email
    unsold = conn.execute(
        "SELECT COUNT(*) FROM products WHERE id NOT IN (SELECT product_id FROM order_items)"
    ).fetchone()[0]
    no_email = conn.execute("SELECT COUNT(*) FROM customers WHERE email IS NULL").fetchone()[0]
    idle = conn.execute(
        "SELECT COUNT(*) FROM customers WHERE id NOT IN (SELECT customer_id FROM orders)"
    ).fetchone()[0]
    if unsold == 0:
        raise SystemExit("nenhum produto sem encomendas: fw-pg-8 ficaria vazio")
    if no_email == 0:
        raise SystemExit("nenhum cliente sem email: fw-pg-9 ficaria vazio")
    if idle == 0:
        raise SystemExit("nenhum cliente sem encomendas: fw-pg-5 ficaria vazio")
    conn.close()
    return counts, unsold, no_email, idle


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true",
                        help="valida e mostra o resumo sem escrever")
    args = parser.parse_args()

    rng = random.Random(SEED)
    orders = build_orders(rng)
    items = build_order_items(rng, orders)
    sql = build_sql(CUSTOMERS, orders, items)

    result = validate(sql, orders, items)
    counts, unsold, no_email, idle = result
    print("clientes:{0} encomendas:{1} categorias:{2} produtos:{3} itens:{4}".format(
        counts["customers"], counts["orders"], counts["categories"],
        counts["products"], counts["order_items"]))
    print(f"produtos nunca encomendados: {unsold}; clientes sem email: {no_email}; "
          f"clientes sem encomendas: {idle}")

    if args.dry_run:
        return

    OUT.write_text(sql, encoding="utf-8", newline="\n")
    print(f"escrito {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    sys.exit(main())