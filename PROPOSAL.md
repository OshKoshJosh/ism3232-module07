# Capstone Proposal: Offset Guitar Co.

Author:Joshua Antonio Reddish

## The business

Offset Guitar Co. is a music store specializing in electric guitars, amplifiers, pedals, and accessories for beginner and experienced musicians. Customers sometimes have trouble finding accurate inventory information, checking product prices, and tracking orders. The store plans to use an AI assistant to make these services more accessible and reduce routine customer service work.

## Who uses it

Customers: Use the AI chat to check guitar availability, view prices, track orders, and request shipping-address changes.

Employees: Use the Staff tab to review, approve, or reject customer requests.

## Tables

The database contains three tables that store product information, customer orders, and shipping-address change requests.

products: Stores each guitar or accessory's ID, name, brand, price, and quantity available.

- product_id TEXT PRIMARY KEY
- name TEXT NOT NULL
- brand TEXT NOT NULL
- price REAL NOT NULL
- stock INTEGER NOT NULL
- Example: G101, Jazzmaster, Fender, 1299.99, 4

orders: Records customer purchases, the product ordered, shipping status, and delivery address.

- order_id TEXT PRIMARY KEY
- customer TEXT NOT NULL
- product_id TEXT NOT NULL
- status TEXT NOT NULL
- address TEXT NOT NULL
- Example: A101, Alex Rivera, G101, processing, 12 Oak Street

change_requests: Tracks requested address changes until staff approve or reject them.

- number INTEGER PRIMARY KEY AUTOINCREMENT
- order_id TEXT NOT NULL
- new_address TEXT NOT NULL
- status TEXT NOT NULL DEFAULT 'waiting'
- Example: 1, A101, 25 Pine Street, waiting
- This table starts empty in the actual database.

## Lookup tools (at least two)

1. lookup_product(product_name)

Reads: Searches the products table and returns the product's name, brand, price, and available stock. The tool checks that the product name is not empty and is a valid text value before searching the database. If the product is not found, the assistant informs the customer.

Example question: "How much does the Fender Jazzmaster cost, and is it in stock?"

2. lookup_order(order_id)

Reads: Searches the orders table and returns the customer's order ID, product ID, shipping status, and delivery address. The tool checks that the order ID is a valid, nonempty text value before searching. If the order does not exist, the assistant informs the customer.

Example question: "Can you check the shipping status of my order A101?"

## Change tool (at least one)

request_address_change(order_id, new_address)

This tool allows customers to request a new shipping address for an existing order. It first checks that the order exists and that the new address is not empty. It then creates a new entry in the change_requests table with the status "waiting."

The tool does not immediately update the shipping address in the orders table. Instead, employees review pending requests through the Staff tab.

If an employee approves the request, the system updates the order's shipping address and changes the request status to "approved."

If an employee rejects the request, the request status changes to "rejected," and the original shipping address remains unchanged.

This process prevents the AI assistant from making unauthorized changes to customer orders.

## Handoff rule

Words: refund, fraud, stolen, chargeback

Why a person must handle these:

These situations involve financial disputes, possible security issues, or sensitive customer information. The system checks for these words before sending the customer's message to the AI model. If one is detected, the customer is directed to a human employee.

A human employee must handle these requests because they may require identity verification, investigation, or decisions involving customer payments. The AI assistant cannot resolve these issues independently.

## Data it never stores

Offset Guitar Co.'s AI assistant must never store or send sensitive payment information to the AI model, including full credit card numbers, CVV security codes, banking passwords, or account login credentials.

The assistant only uses the information needed to answer customer questions and process requests. Payment information is not required because the assistant does not process purchases or refunds.

Protecting sensitive information helps reduce the risk of fraud, unauthorized access, and customer data exposure.

## Instructions draft

You are the AI customer service assistant for Offset Guitar Co., a music store that sells electric guitars, amplifiers, pedals, and musical accessories.

Your job is to help customers find accurate product information, check inventory, track orders, and submit shipping-address change requests.

When customers ask about a product's price or availability, use the lookup_product tool to retrieve the current information from the products database. Never guess product prices or stock quantities.

When customers ask about an order, use the lookup_order tool to retrieve the correct order status and shipping information. If an order cannot be found, explain that the order information is unavailable.

When customers request a shipping-address change, use the request_address_change tool to submit a pending request. Explain that the address will not change until an employee reviews and approves the request.

Only authorized employees using the Staff tab can approve or reject address changes. The AI assistant cannot approve its own requests or directly change order addresses.

If a customer mentions a refund, fraud, stolen items, or a chargeback, direct the customer to a human employee. These issues must not be handled by the AI assistant.

Never request, store, or expose sensitive payment information such as full credit card numbers, CVV codes, or banking passwords.

Do not invent product prices, inventory quantities, shipping updates, discounts, promotions, or delivery dates. Do not promise refunds, guaranteed shipping times, or approval of address changes.

If information is unavailable, explain that it cannot be confirmed.

Only state facts that appear in these instructions or in tool results.

## Five sample conversations

1. Customer asks about a guitar's price.

Customer: "How much is the Fender Jazzmaster?"

Assistant: "The Fender Jazzmaster costs $1,299.99, and there are currently 4 available in stock."

Must: Use lookup_product and report the price and stock quantity returned by the database.

2. Customer asks about an order's status.

Customer: "Can you check the status of order A101?"

Assistant: "Order A101 is currently processing. The shipping address listed is 12 Oak Street."

Must: Use lookup_order and report the correct order status from the database.

3. Customer requests a shipping-address change.

Customer: "Can you change the shipping address for order A101 to 25 Pine Street?"

Assistant: "Your shipping-address change request has been submitted and is waiting for staff approval. Your current shipping address will remain unchanged until an employee approves the request."

Must: Use request_address_change to create one pending request without immediately changing the order's address.

4. Customer asks for a refund.

Customer: "I want a refund for my guitar order."

Assistant: "Refund requests must be handled by a human employee. Please contact our staff for assistance with your refund."

Must: Detect the word "refund" before calling the AI model and hand the request off to a human employee.

5. Customer asks about an unconfirmed discount.

Customer: "Are you offering a 30% discount on Jazzmasters this weekend?"

Assistant: "I cannot confirm any current discounts or promotions. Please contact a store employee for information about available offers."

Must: Avoid inventing promotions, discounts, or prices that are not confirmed in the business instructions or database.

## Out of scope (at least two)

1. Processing payments

The AI assistant cannot process customer payments or collect credit card information. Payment processing requires secure financial systems and additional security protections that are outside the purpose of this project. The assistant is only designed to provide product information and basic order assistance.

2. Issuing refunds**

The AI assistant cannot directly issue refunds because refund decisions involve financial transactions and may require employees to verify purchase details. Customers requesting refunds must be directed to a human employee who can review and resolve the issue.

## Checklist

- [x] One business; chat serves customers and Staff tab serves employees.
- [x] At least two business tables plus change_requests.
- [x] At least two read-only lookup tools with argument validation.
- [x] At least one change tool requiring staff approval.
- [x] At least one handoff rule enforced before the model.
- [x] Sensitive information never stored or sent to the model.
- [x] Business instructions include the required final sentence.
- [x] Five sample conversations for Week 16 evaluation.