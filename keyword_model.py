# keyword_model.py
# Author: Joshua Reddish

import re


class KeywordModel:
    """A stand-in model that uses keyword rules instead of AI."""

    def decide(self, instructions, history, tools):
        """Return a reply or tool request based on the last message."""
        last = history[-1]

        if last["role"] == "tool":
            return {"text": last["content"]}

        text = last["content"]
        lower = text.lower()

        # Find an order ID such as A101.
        order_match = re.search(r"\bA\d+\b", text, re.IGNORECASE)

        if "order" in lower or "shipping" in lower:
            if order_match:
                return {
                    "tool": "lookup_order",
                    "arguments": {"order_id": order_match.group().upper()},
                }
            return {"text": "Please provide your order ID, like A101."}

        # Look for products mentioned by the customer.
        products = [
            "Jazzmaster",
            "Custom Shop Les Paul",
            "JCM800 Amp Head",
            "Custom Stratocaster Firemist Silver",
            "Guitar Straps",
        ]

        for product in products:
            if product.lower() in lower:
                return {
                    "tool": "lookup_product",
                    "arguments": {"product_name": product},
                }

        if "hello" in lower or "hi" == lower.strip():
            return {"text": "Hello! Welcome to Offset Guitar Co. How can I help?"}

        return {
            "text": (
                "I can help you check guitar prices, inventory, "
                "and order statuses. What would you like to know?"
            )
        }
