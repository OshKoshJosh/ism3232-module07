# main.py
# Author: Joshua Reddish
# Offset Guitar Co. terminal chatbot

import database
from agent import SupportChatbot
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import DB_FILE, INSTRUCTIONS, MODEL_NAME
from tools import GuitarTools


def customer_chat():
    """Run the customer support chatbot."""
    tools = GuitarTools(DB_FILE)

    model = FallbackModel(
        OllamaModel(MODEL_NAME),
        KeywordModel(),
    )

    chatbot = SupportChatbot(
        "Offset Guitar Co.",
        INSTRUCTIONS,
        tools,
        model,
    )

    print("\nWelcome to Offset Guitar Co.!")
    print("Ask about products, orders, or shipping.")
    print("Type 'quit' to return to the main menu.\n")

    while True:
        message = input("You: ").strip()

        if message.lower() == "quit":
            break

        if not message:
            continue

        reply = chatbot.respond(message)
        print(f"Assistant: {reply}\n")


def staff_menu():
    """Review and process customer address-change requests."""
    while True:
        print("\n--- Staff Menu ---")
        print("1. View waiting requests")
        print("2. Approve a request")
        print("3. Reject a request")
        print("4. View all orders")
        print("5. Return to main menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            requests = database.waiting_requests(DB_FILE)

            if not requests:
                print("No waiting requests.")
            else:
                for request in requests:
                    print(
                        f"Request {request['number']}: "
                        f"Order {request['order_id']} -> "
                        f"{request['new_address']}"
                    )

        elif choice == "2":
            number = input("Request number to approve: ").strip()

            if not number.isdigit():
                print("Please enter a valid request number.")
                continue

            if database.approve_request(DB_FILE, int(number)):
                print("Request approved. Shipping address updated.")
            else:
                print("Request not found or already processed.")

        elif choice == "3":
            number = input("Request number to reject: ").strip()

            if not number.isdigit():
                print("Please enter a valid request number.")
                continue

            if database.reject_request(DB_FILE, int(number)):
                print("Request rejected. Shipping address unchanged.")
            else:
                print("Request not found or already processed.")

        elif choice == "4":
            orders = database.all_orders(DB_FILE)

            for order in orders:
                print(
                    f"{order['order_id']} | "
                    f"{order['customer']} | "
                    f"{order['status']} | "
                    f"{order['address']}"
                )

        elif choice == "5":
            break

        else:
            print("Invalid option. Try again.")


def main():
    """Create the database and show the main menu."""
    database.create_tables(DB_FILE)

    while True:
        print("\n=== Offset Guitar Co. ===")
        print("1. Customer Chat")
        print("2. Staff Menu")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            customer_chat()

        elif choice == "2":
            staff_menu()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
