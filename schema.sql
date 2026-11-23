CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    brand TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
);

INSERT OR IGNORE INTO products
(product_id, name, brand, price, stock)
VALUES ('G101', 'Jazzmaster', 'Fender', 1299.99, 4);

INSERT OR IGNORE INTO products
(product_id, name, brand, price, stock)
VALUES ('G102', 'Custom Shop Les Paul', 'Gibson', 2199.00, 2);

INSERT OR IGNORE INTO products
(product_id, name, brand, price, stock)
VALUES ('G103', 'JCM800 Amp Head', 'Marshall', 2899.00, 5);

INSERT OR IGNORE INTO products
(product_id, name, brand, price, stock)
VALUES ('G104', 'Custom Stratocaster Firemist Silver', 'Fender', 6899.00, 1);

INSERT OR IGNORE INTO products
(product_id, name, brand, price, stock)
VALUES ('G105', 'Guitar Straps', 'Ernie Ball', 40.00, 25);


CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer TEXT NOT NULL,
    product_id TEXT NOT NULL,
    status TEXT NOT NULL,
    address TEXT NOT NULL
);

INSERT OR IGNORE INTO orders
(order_id, customer, product_id, status, address)
VALUES ('A101', 'Alex Rivera', 'G101', 'processing', '12 Oak Street');

INSERT OR IGNORE INTO orders
(order_id, customer, product_id, status, address)
VALUES ('A102', 'Jordan Mitchell', 'G102', 'shipped', '45 Maple Street');

INSERT OR IGNORE INTO orders
(order_id, customer, product_id, status, address)
VALUES ('A103', 'Taylor Brooks', 'G103', 'processing', '78 Pine Avenue');

INSERT OR IGNORE INTO orders
(order_id, customer, product_id, status, address)
VALUES ('A104', 'Cameron Davis', 'G104', 'delivered', '102 Cedar Lane');

INSERT OR IGNORE INTO orders
(order_id, customer, product_id, status, address)
VALUES ('A105', 'Morgan Parker', 'G105', 'shipped', '36 Willow Drive');


CREATE TABLE IF NOT EXISTS change_requests (
    number INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT NOT NULL,
    new_address TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'waiting'
);
