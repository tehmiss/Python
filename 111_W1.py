"""
This program calculates your recommended heart rate range for exercise.
- Maximum heart rate = 220 - your age
- Recommended exercise heart rate = 65% to 85% of maximum heart rate
The program continues to ask for your age until you choose to stop.
"""

# Variable to control whether the user wants to enter a new age
again = True

# Function to ask the user if they want to enter a new age
def ask_again():
    while True:  # Loop until the user enters a valid answer
        answer = input("Would you like to enter a new age? (yes/no): ").lower()
        if answer == 'yes':
            return True  # User wants to continue
        elif answer == 'no':
            return False  # User wants to stop
        else:
            # If the user types anything else, print error and ask again
            print("Invalid answer, please type 'yes' or 'no'.")
            continue  # Restart the loop to ask again

# Main loop of the program
while True:
    try:
        # Ask the user for their age and convert it to an integer
        age = int(input("How old are you? "))
    except ValueError:
        # If the user types something that's not a number, print an error
        print("Invalid answer, please use numbers.")
        continue  # Restart the loop and ask for age again
    
    # Calculate the maximum heart rate
    heart_rate = 220 - age
    print(f"Your maximum heart rate per minute is {heart_rate}.\n")

    # Calculate the recommended heart rate range for exercise
    low_rate = heart_rate * 0.65  # 65% of max heart rate
    high_rate = heart_rate * 0.85  # 85% of max heart rate

    # Display the recommended range, rounded to whole numbers
    print(f"To strengthen your heart you should keep your heart rate "
          f"between {low_rate:.0f} and {high_rate:.0f} per minute.")

    # Ask the user if they want to enter a new age
    again = ask_again()
    if not again:  # If the user says 'no', exit the loop
        print("Thank you for your time.")
        break  # Exit the main loop

# Wait for the user to press Enter before closing the program
input("Press 'Enter' to exit")
