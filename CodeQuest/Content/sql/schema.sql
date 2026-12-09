-- Dataseto minimo e determinístico para os exercícios de SQL.
-- Corre num ficheiro :memory: antes de cada consulta do utilizador.
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    amount INTEGER NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

INSERT INTO customers (id, name, city) VALUES
    (1, 'Ada', 'Lisbon'),
    (2, 'Bruno', 'Porto'),
    (3, 'Carla', 'Lisbon'),
    (4, 'Diego', 'Braga'),
    (5, 'Elena', 'Porto'),
    (6, 'Fabio', 'Lisbon');

INSERT INTO orders (id, customer_id, amount, status) VALUES
    (1, 1, 120, 'paid'),
    (2, 1, 80, 'paid'),
    (3, 2, 45, 'pending'),
    (4, 3, 200, 'paid'),
    (5, 3, 30, 'cancelled'),
    (6, 4, 75, 'paid'),
    (7, 5, 60, 'pending'),
    (8, 5, 90, 'paid'),
    (9, 6, 15, 'pending'),
    (10, 2, 110, 'paid');
