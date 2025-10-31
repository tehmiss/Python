import datetime

day = datetime.datetime.now().strftime("%A").lower()

total = float(input("What is your total? "))
discount = total * 0.10
sale_tax = total *0.06

if total >= 50:
    if day == "tuesday" or day == "wednesday":
        total -= discount
    
total += sale_tax

if total >= 50:
    if day == "tuesday" or day == "wednesday":
        print(f"Discount applied: ${discount:.2f}")
print(f"Sales tax: ${sale_tax:.2f}")
print(f"Final total: ${total:.2f}")

input("")