numbers = []

print("Enter a list of numbers, type 0 when finished.")

while True:
    entry = int(input("Enter number: "))
    if entry == 0:
        break
    numbers.append(entry)

if numbers:
    total = sum(numbers)
    average = total /len(numbers)
    large = max(numbers)
    
    print(f"The sum is: {total}")
    print(f"The average is: {average}")
    print(f"The largest number is: {large}")
    
else:
    print("No numbers were entered.")
input("")