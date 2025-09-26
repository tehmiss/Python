#Author Thomas Strong

yes = True

while yes:
    grade = int(input("What is your score? "))
    if grade >= 0 and grade <= 100:
        
        if grade < 60:
            print("Unfortunately, you have recieved an F")

        elif grade <= 60:
            print("Passed, you have recieved a D-")
            
        elif grade <= 63:
            print("Passed, you have recieved a D-")
            
        elif grade <= 66:
            print("Passed, you have recieved a D")
            
        elif grade <= 67:
            print("Passed, you have recieved a D+")

        elif grade <= 70:
            print("Passed, you have recieved a C-")

        elif grade <= 73:
            print("Passed, you have recieved a C-")
            
        elif grade <= 76:
            print("Passed, you have recieved a C")
            
        elif grade <= 77:
            print("Passed, you have recieved a C+")
            
        elif grade <= 80:
            print("Passed, you have recieved a B-")

        elif grade <= 83:
            print("Passed, you have recieved a B-")
            
        elif grade <= 86:
            print("Passed, you have recieved a B")
            
        elif grade <= 87:
            print("Passed, you have recieved a B+")
            
        elif grade <= 90:
            print("Passed, you have recieved an A-")

        elif grade <= 93:
            print("Passed, you have recieved an A-")
            
        elif grade <= 96:
            print("Passed, you have recieved an A")
        
    else:
            print("Invalid score. Please enter a value between 0 and 100.")
    
    while True:
        answer = input("Enter score again? y/n\n")
        
        if answer.lower() == 'n':
            yes = False
            print("Press Enter to exit.")
            input()
            break
        elif answer.lower() == 'y':
            break
        else:
            print("Invalid answer. Try again.")