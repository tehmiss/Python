# Author: Thomas Strong
"""
Meal Price Calculator Program
This program calculates the subtotal, sales tax, total, and change for a group
of adults and children eating at a restaurant. It makes sure sales tax and 
payment amounts are valid and even asks for extra payment if not enough is given.
"""

# Ask for the price of meals and number of customers
C_price = float(input("What is the price of a child's meal? "))
A_price = float(input("What is the price of a adult's meal? "))
children_number = int(input("How many children are there? "))
adult_number = int(input("How many adults are there? "))

# Calculate subtotal (before tax)
subtotal = (C_price * children_number) + (A_price * adult_number)
print("")

print(f"Subtotal: ${subtotal}")
print("")

# Ask for sales tax rate
sales_tax_rate = float(input("What is the sales tax rate? "))

# Make sure the tax rate is valid (0 or higher)
while sales_tax_rate < 1:
    print("Please enter a number 0 or greater")
    sales_tax_rate = float(input())

# Calculate sales tax and total cost
sales_tax = subtotal * (sales_tax_rate / 100)
total = subtotal + sales_tax
print(f"Total: ${total}")
print("")

# Ask for payment amount
payment = float(input("What is the payment amount? "))
change = payment - total


# Keep asking for more money if payment is not enough
while change < 0:
    print("Not enough payment, please pay more!")
    extra = float(input("additional payment: "))
    payment += extra
    change = round(payment - total, 2) # Round to 2 decimal places

# Show the change owed to the customer
print(f"Change: ${change}")

print("")
# Pause so the program doesn’t close immediately
input("Press Enter to close program")