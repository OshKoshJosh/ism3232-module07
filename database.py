# database.py
# Author: Joshua Antonio Reddish

import sqlite3


def query_all(db_file, sql, values=()):
    """Run a SELECT and return every row as a dictionary."""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, values).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def query_one(db_file, sql, values=()):
    """Run a SELECT and return the first row as a dictionary, or None."""
    rows = query_all(db_file, sql, values)
    if rows == []:
        return None
    return rows[0]


def change(db_file, sql, values=()):
    """Run an INSERT or UPDATE, save it, and return the ID of the last row inserted."""
    conn = sqlite3.connect(db_file)
    cursor = conn.execute(sql, values)
    conn.commit()
    row_id = cursor.lastrowid
    conn.close()
    return row_id


def create_tables(db_file):
    """Create the tables and the sample rows, unless they are already there."""
    with open("schema.sql") as f:
        script = f.read()
    conn = sqlite3.connect(db_file)
    conn.executescript(script)
    conn.commit()
    conn.close()


def find_order(db_file, order_id):
    """Return one order, or None if there is no order with exactly this ID."""
    return query_one(db_file, "SELECT * FROM orders WHERE order_id = ?", (order_id,))


def find_product(db_file, product_name):
    """Find a product by its exact name, ignoring capitalization."""
    return query_one(
        db_file,
        "SELECT * FROM products WHERE LOWER(name) = LOWER(?)",
        (product_name,),
    )


def product_names(db_file):
    """Return the names of all products in the store."""
    rows = query_all(db_file, "SELECT name FROM products")
    return [row["name"] for row in rows]


def add_change_request(db_file, order_id, new_address):
    """Create a pending address-change request for staff approval."""
    return change(
        db_file,
        """
        INSERT INTO change_requests (order_id, new_address, status)
        VALUES (?, ?, 'waiting')
        """,
        (order_id, new_address),
    )


def find_request(db_file, number):
    """Find an address-change request by its number."""
    return query_one(
        db_file,
        "SELECT * FROM change_requests WHERE number = ?",
        (number,),
    )


def waiting_requests(db_file):
    """Return all address-change requests waiting for staff."""
    return query_all(
        db_file,
        "SELECT * FROM change_requests WHERE status = 'waiting'",
    )


def approve_request(db_file, number):
    """Approve a waiting request and update the order's address."""
    conn = sqlite3.connect(db_file)

    try:
        cursor = conn.execute(
            """
            SELECT order_id, new_address
            FROM change_requests
            WHERE number = ? AND status = 'waiting'
            """,
            (number,),
        )
        request = cursor.fetchone()

        if request is None:
            return False

        cursor = conn.execute(
            "UPDATE orders SET address = ? WHERE order_id = ?",
            (request[1], request[0]),
        )

        if cursor.rowcount != 1:
            conn.rollback()
            return False

        conn.execute(
            "UPDATE change_requests SET status = 'approved' WHERE number = ?",
            (number,),
        )
        conn.commit()
        return True

    finally:
        conn.close()


def reject_request(db_file, number):
    """Reject a waiting request without changing the shipping address."""
    conn = sqlite3.connect(db_file)

    try:
        cursor = conn.execute(
            """
            UPDATE change_requests
            SET status = 'rejected'
            WHERE number = ? AND status = 'waiting'
            """,
            (number,),
        )
        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()


def all_orders(db_file):
    """Return all customer orders for the staff view."""
    return query_all(
        db_file,
        "SELECT * FROM orders ORDER BY order_id",
    )


def status_report(db_file):
    """Return how many orders have each status."""
    sql = (
        "SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY status"
    )
    return query_all(db_file, sql)


def restock(db_file, name, stock):
    """Set how many of one product are in stock."""
    change(db_file, "UPDATE products SET stock = ? WHERE name = ?", (stock, name))


def reset_database(db_file):
    """Delete all three tables, then build them again from schema.sql."""
    conn = sqlite3.connect(db_file)
    conn.execute("DROP TABLE IF EXISTS change_requests")
    conn.execute("DROP TABLE IF EXISTS orders")
    conn.execute("DROP TABLE IF EXISTS products")
    conn.commit()
    conn.close()
    create_tables(db_file)
