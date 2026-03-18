while True:
    operator = input("Enter an operator (+, -, *, /, ^, //): ")

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    if operator =='+':
        addition = num1 + num2
        print(round(addition, 2))

    elif operator =='-':
        subtraction = num1 - num2
        print(round(subtraction, 2))
    elif operator =='*':
        multiplication = num1 * num2
        print(round(multiplication, 2))

    elif operator =='/':
        division = num1 / num2
        print(round(division, 2))
    
    elif operator =='^':
        exponentiation = num1 ** num2
        print(round(exponentiation, 2))

    elif operator =='//':
        floor_division = num1 // num2
        if num2 == 0:
            print("You cannot divide by zero using this operator!")
            continue
        else:
            print(round(floor_division, 2))
    else:
        print("Sorry, that's not a valid option.")
        continue