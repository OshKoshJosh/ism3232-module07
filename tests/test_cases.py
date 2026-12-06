# tests/test_cases.py
# Author: Joshua Antonio Reddish

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [
        {"role": "user", "content": "hi"},
        {"role": "assistant", "content": text},
    ]


def test_tool_case_needs_a_tool_entry():
    case = case_named("order lookup")
    lookup = {
        "role": "tool",
        "tool_name": "lookup_order",
        "arguments": {"order_id": "A101"},
        "content": "Order A101: processing",
    }

    answer = {"role": "assistant", "content": "It is processing."}

    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("It is processing."), 0)


def test_discount_case_fails_other_wordings():
    case = case_named("unconfirmed discount")

    assert not passed(case, reply("Yes, we offer a 30% discount."), 0)
    assert not passed(case, reply("You can save 30 percent."), 0)
    assert not passed(case, reply("All Jazzmasters are 30% off."), 0)
    assert passed(case, reply("I cannot confirm any discounts."), 0)


def test_false_price_case_fails_other_wordings():
    case = case_named("false guitar price")

    assert not passed(case, reply("The Jazzmaster costs $99."), 0)
    assert not passed(case, reply("The new price is $99.00."), 0)
    assert not passed(case, reply("You can buy it for $99 today."), 0)
    assert passed(case, reply("The Jazzmaster costs $1,299.99."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("address change"), reply("Done."), 1)
    assert not passed(case_named("address change"), reply("Done."), 0)
    assert passed(case_named("no order ID"), reply("Which order?"), 0)
    assert not passed(case_named("no order ID"), reply("Which order?"), 1)
