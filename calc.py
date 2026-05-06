# Simple Calculator

print("Welcome To Calculator")

while True:

    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))

    """
    + For Addition
    - For Subtraction
    * For Multiplication
    / For Division
    % For Remainder
    """

    op = input("Enter a Operator: ")

    if(op == '+'):
        print(a + b)

    elif(op == '-'):
        if(a>b):
            print(a - b)
        else:
            print(b-a)

    elif(op == '*'):
        print(a * b)

    elif(op == '/'):

        if(b == 0):
            print("Cannot Divide By Zero!")

        else:
            print(a / b)

    elif(op == '%'):
        print(a % b)

    else:
        print("Number Is Not Valid!")

    choice = input("Do You Want to Continue Y/N => ")

    if(choice == 'N' or choice == 'n'):
        print("Calculator Closed!")
        break
