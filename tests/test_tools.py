import database
from tools import GuitarTools


def make_tools(tmp_path):
    """Create tools connected to a temporary database."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return GuitarTools(db_file)


def test_order_lookup_with_customer_id(tmp_path):
    """Allow lookup when the customer provided the order ID."""
    tools = make_tools(tmp_path)

    history = [{"role": "user", "content": "Where is my order A101?"}]

    result = tools.run(
        "lookup_order",
        {"order_id": "A101"},
        history,
    )

    assert "processing" in result


def test_unknown_tool_is_refused(tmp_path):
    """Reject a tool that is not available."""
    tools = make_tools(tmp_path)

    result = tools.run("delete_all_orders", {}, [])

    assert "There is no tool named" in result


def test_missing_order_id_is_refused(tmp_path):
    """Reject a lookup without an order ID."""
    tools = make_tools(tmp_path)

    result = tools.run(
        "lookup_order",
        {},
        [{"role": "user", "content": "Where is my order?"}],
    )

    assert "missing" in result.lower()


def test_invented_order_id_is_refused(tmp_path):
    """The chatbot must not invent an order ID."""
    tools = make_tools(tmp_path)

    history = [{"role": "user", "content": "Where is my order?"}]

    result = tools.run(
        "lookup_order",
        {"order_id": "A101"},
        history,
    )

    assert "has not given that order ID" in result


def test_invented_address_is_refused(tmp_path):
    """The chatbot must not invent a shipping address."""
    tools = make_tools(tmp_path)

    history = [
        {
            "role": "user",
            "content": "Change order A101 to my new address.",
        }
    ]

    result = tools.run(
        "request_address_change",
        {
            "order_id": "A101",
            "new_address": "99 Guitar Lane",
        },
        history,
    )

    assert "has not given that address" in result


def test_address_change_waits_for_staff(tmp_path):
    """A valid request must not immediately change the address."""
    tools = make_tools(tmp_path)

    history = [
        {
            "role": "user",
            "content": "Change order A101 to 99 Guitar Lane.",
        }
    ]

    original = database.find_order(tools.db_file, "A101")["address"]

    result = tools.run(
        "request_address_change",
        {
            "order_id": "A101",
            "new_address": "99 Guitar Lane",
        },
        history,
    )

    assert "sent to staff" in result

    order = database.find_order(tools.db_file, "A101")
    assert order["address"] == original

    requests = database.waiting_requests(tools.db_file)
    assert len(requests) == 1
    assert requests[0]["new_address"] == "99 Guitar Lane"
