import math
from datetime import datetime

#loop to let the user do more than one tire
while True:
    width = float(input("Enter tire width in mm: "))
    aspect_ratio = float(input("Enter tires aspect ratio: "))
    diameter = float(input("Enter tires diameter of the wheel in inches: "))
    
    #The equation to get the volume
    volume = (math.pi * (width ** 2) * aspect_ratio * (width * aspect_ratio + 2540 * diameter)) / 10**10

    print(f"The approximate volume is {volume:.2f} liters")
    
    #grab date from the computer
    date = datetime.now()
    
    #Put everything to a txt file named volumes.txt
    with open("volumes.txt", "a") as file:
        file.write(f"{date:%Y-%m-%d}, Width: {width}mm, Aspect Ratio: {aspect_ratio}, Diameter: {diameter}in, Volume: {volume:.2f}L\n")
        
    print("Date saved to volumes.txt.")
    answer = input("Enter another tire? (yes/no): ").lower()
    
    #Continue the loop with yes
    if answer != "yes":
        print("Thank you for your time!")
        break
        