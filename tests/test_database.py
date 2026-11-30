import database


def make_db(tmp_path):
    """Create a fresh test database."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return db_file


def test_schema_can_run_twice(tmp_path):
    """Running the schema twice should not duplicate products."""
    db_file = make_db(tmp_path)

    database.create_tables(db_file)

    products = database.query_all(db_file, "SELECT * FROM products")

    assert len(products) == 5


def test_find_order_by_exact_id(tmp_path):
    """Look up an order using its exact ID."""
    db_file = make_db(tmp_path)

    order = database.find_order(db_file, "A101")

    assert order is not None
    assert order["customer"] == "Alex Rivera"
    assert order["status"] == "processing"


def test_sql_injection_is_treated_as_text(tmp_path):
    """SQL injection input must not return an unrelated order."""
    db_file = make_db(tmp_path)

    order = database.find_order(db_file, "A101' OR '1'='1")

    assert order is None


def test_approve_address_change(tmp_path):
    """Staff approval should update an address only once."""
    db_file = make_db(tmp_path)

    number = database.add_change_request(db_file, "A101", "99 Guitar Lane")

    request = database.find_request(db_file, number)
    assert request["status"] == "waiting"

    original = database.find_order(db_file, "A101")
    assert original["address"] != "99 Guitar Lane"

    assert database.approve_request(db_file, number) is True

    updated = database.find_order(db_file, "A101")
    assert updated["address"] == "99 Guitar Lane"

    assert database.find_request(db_file, number)["status"] == "approved"
    assert database.approve_request(db_file, number) is False


def test_reject_address_change(tmp_path):
    """Rejected requests must never change the shipping address."""
    db_file = make_db(tmp_path)

    original = database.find_order(db_file, "A102")["address"]

    number = database.add_change_request(db_file, "A102", "77 Silver Street")

    assert database.reject_request(db_file, number) is True

    request = database.find_request(db_file, number)
    assert request["status"] == "rejected"

    order = database.find_order(db_file, "A102")
    assert order["address"] == original

    assert database.approve_request(db_file, number) is False
