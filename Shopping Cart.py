#Author Thomas Strong
"""
Online Store Shopping Cart Program

This program simulates a simple online store where users can:
1. Add items with their prices to a shopping cart
2. Display the current contents of the cart
3. Remove items from the cart
4. Compute the total cost of all items
5. Quit the program

The program runs in a loop until the user chooses to quit.
"""
# Welcome message for the online store
print("Welcome to your online store.\n"
      "Please select one of the following options by typing the number associated with it.\n")

# Lists to keep track of items and their prices
items = []   # Stores the names of items in the cart
prices = []  # Stores the prices corresponding to each item
total = 0    # Variable to store the total cost of items

# Function to display menu options and get user input
def options():
    choice = input(
        "1. Add a new item\n"
        "2. Display the contents of the shopping cart\n"
        "3. Remove an item\n"
        "4. Compute the total\n"
        "5. Quit\n"
    )
    return choice  # Returns the user's menu selection

# Main program loop: continues until the user chooses to quit
while True: 
    choice = options()  # Show menu and get the user's choice

    # Option 1: Add new items to the shopping cart
    if choice == "1":
        again = "yes"  # Control variable to allow multiple items to be added
        while again == "yes":
            item = input("Enter the name of the item you want to add: ")  # Ask for item name
            cost = float(input("Enter the price of the item you added: $"))  # Ask for item price and convert to float
            items.append(item)   # Add item name to the items list
            prices.append(cost)  # Add price to the prices list
            
            # Ask if the user wants to add another item
            again = input("Add another item? (yes/no)\n").lower()
            print("")  # Add a blank line for readability

    # Option 2: Display all items currently in the shopping cart
    elif choice == "2":
        print("You have in your cart:\n")
        for i in range(len(items)):  # Loop through all items
            print(f"{items[i]} - ${prices[i]:.2f}")  # Print item and price (formatted to 2 decimal places)

    # Option 3: Remove an item from the shopping cart
    elif choice == "3":
        again = "yes"  # Control variable for removing multiple items
        while again == "yes":
            if not items:  # Check if the cart is empty
                print("Your cart is empty.\n")
                break  # Exit the removal loop if there are no items
            
            # Display all items in the cart
            print("Items in your cart:")
            for item_name in items:
                print(item_name)

            # Ask user which item to remove
            remove = input("Enter the name of the item you want to remove: ").lower()

            # Remove the item if it exists in the cart
            if remove in items:
                index = items.index(remove)  # Find the index of the item
                items.pop(index)             # Remove the item from items list
                prices.pop(index)            # Remove the corresponding price
                print(f"{remove} has been removed from your cart.\n")
            else:
                print(f"{remove} is not in your cart.\n")  # Handle case if item is not found
            
            # Ask if the user wants to remove another item
            again = input("Remove another item? (yes/no)\n").lower()
            print("")  # Blank line for readability

    # Option 4: Compute and display the total price of all items in the cart
    elif choice == "4":
        total = 0  # Reset total each time this option is selected
        for i in range(len(prices)):
            total += prices[i]  # Add each item's price to total
        print(f"Your total is ${total:.2f}\n")  # Display total formatted to 2 decimal places
           
    # Option 5: Quit the program
    elif choice == "5":
        print("Thank you for shopping")  # Goodbye message
        break  # Exit the main loop, ending the program
    
    # Handle invalid menu selections
    else:
        print("Invalid, try again!\n")
