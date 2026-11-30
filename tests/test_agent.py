# tests/test_agent.py
# Author: Joshua Reddish

from agent import SupportChatbot


class SimpleTools:
    """A small stand-in toolbox for testing the chatbot."""

    def tool_list(self):
        return []

    def run(self, name, arguments, history):
        return "Test tool result"


class SimpleModel:
    """A fake model that returns a predictable answer."""

    def decide(self, instructions, history, tools):
        return {"text": "Welcome to Offset Guitar Co.!"}


def test_chatbot_greeting():
    chatbot = SupportChatbot(
        "Offset Guitar Co.",
        "You are a guitar store assistant.",
        SimpleTools(),
        SimpleModel(),
    )

    reply = chatbot.respond("Hello")

    assert reply == "Welcome to Offset Guitar Co.!"
    assert chatbot.count_user_messages() == 1


def test_chatbot_handoff():
    chatbot = SupportChatbot(
        "Offset Guitar Co.",
        "You are a guitar store assistant.",
        SimpleTools(),
        SimpleModel(),
    )

    reply = chatbot.respond("I need a refund")

    assert "human agent" in reply.lower()
    assert chatbot.count_user_messages() == 1


def test_chatbot_calls_tool():
    from fake_model import FakeModel

    model = FakeModel(
        [
            {
                "tool": "lookup_product",
                "arguments": {"product_name": "Jazzmaster"},
            },
            {"text": "The Jazzmaster is available."},
        ]
    )

    chatbot = SupportChatbot(
        "Offset Guitar Co.",
        "You are a guitar store assistant.",
        SimpleTools(),
        model,
    )

    reply = chatbot.respond("Do you have a Jazzmaster?")

    assert reply == "The Jazzmaster is available."
    assert model.calls == 2
    assert chatbot.history[1]["role"] == "tool"
    assert chatbot.history[1]["tool_name"] == "lookup_product"
