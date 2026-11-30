# tools.py
# Offset Guitar Co.

import database


class GuitarTools:
    """Database tools for Offset Guitar Co.'s customer assistant."""

    def __init__(self, db_file):
        self.db_file = db_file

    def tool_list(self):
        """Return the tools available to the chatbot."""
        return [
            self.lookup_product,
            self.lookup_order,
            self.request_address_change,
            self.check_request,
        ]

    def lookup_product(self, product_name):
        """Look up a product's price and availability.

        Args:
            product_name: The name of the guitar, amp, or accessory.
        """
        product = database.find_product(self.db_file, product_name)

        if product is None:
            return "That product was not found."

        return (
            f"{product['name']} by {product['brand']} costs "
            f"${product['price']:.2f} and has "
            f"{product['stock']} in stock."
        )

    def lookup_order(self, order_id):
        """Look up the shipping status of a customer order.

        Args:
            order_id: The customer's order ID, like A101.
        """
        order = database.find_order(self.db_file, order_id.upper())

        if order is None:
            return "No order with that ID was found."

        return f"Order {order['order_id']} is {order['status']}."

    def request_address_change(self, order_id, new_address):
        """Submit an address change for staff approval.

        Args:
            order_id: The customer's order ID, like A101.
            new_address: The new shipping address.
        """
        order_id = order_id.upper()

        if database.find_order(self.db_file, order_id) is None:
            return "No order with that ID was found."

        number = database.add_change_request(self.db_file, order_id, new_address)

        return f"Request {number} was sent to staff. The address has not changed yet."

    def check_request(self, number):
        """Check the status of an address-change request.

        Args:
            number: The request number, like 1.
        """
        try:
            request = database.find_request(self.db_file, int(number))
        except (ValueError, OverflowError):
            return "Please provide a valid request number."

        if request is None:
            return f"There is no request {number}."

        order_id = request["order_id"]
        status = request["status"]

        if status == "waiting":
            return f"Request {number} for order {order_id} is waiting for staff."

        return f"Request {number} for order {order_id} was {status}."

    def clean(self, arguments, key):
        """Get an argument as text without extra spaces."""
        return str(arguments.get(key, "")).strip()

    def words(self, text):
        """Convert text into lowercase words for comparison."""
        cleaned = []
        for word in text.lower().split():
            cleaned.append(word.strip("?.!,#"))
        return " " + " ".join(cleaned) + " "

    def customer_said(self, history, text):
        """Check whether the customer actually provided this information."""
        wanted = self.words(text)

        for message in history:
            if message["role"] == "user" and wanted in self.words(message["content"]):
                return True

        return False

    def run(self, name, arguments, history):
        """Validate a tool request before running it."""

        if name == "lookup_product":
            product_name = self.clean(arguments, "product_name")

            if product_name == "":
                return "The product name is missing. Ask the customer."

            return self.lookup_product(product_name)

        if name == "lookup_order":
            order_id = self.clean(arguments, "order_id")

            if order_id == "":
                return "The order ID is missing. Ask the customer for it."

            if not self.customer_said(history, order_id):
                return "The customer has not given that order ID. Ask them for it."

            return self.lookup_order(order_id)

        if name == "request_address_change":
            order_id = self.clean(arguments, "order_id")
            new_address = self.clean(arguments, "new_address")

            if order_id == "" or new_address == "":
                return "The order ID and new address are both required."

            if not self.customer_said(history, order_id):
                return "The customer has not given that order ID. Ask them for it."

            if not self.customer_said(history, new_address):
                return "The customer has not given that address. Ask them for it."

            return self.request_address_change(order_id, new_address)

        if name == "check_request":
            number = self.clean(arguments, "number")

            if number == "":
                return "The request number is missing. Ask the customer for it."

            if not self.customer_said(history, number):
                return (
                    "The customer has not given that request number. Ask them for it."
                )

            return self.check_request(number)

        return f"There is no tool named {name}."
