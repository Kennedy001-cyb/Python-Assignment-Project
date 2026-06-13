print("Welcome to Zeekon Calc")

# For Adddition
def add(a,b):
    return a+b

# For Subtraction
def minus(a,b):
    return a-b

# For Multiplication
def multiplication(a,b):
    return a*b

# For Division
def divide(a,b):
    if b==0:
        return "Error: Division by zero is not allowed"
    return a/b

while True:
# Try Except
    try:
        num1=int(input("Enter a number: "))
        num2=int(input("Enter another number: "))
    except ValueError:
        print("Invalid Input: Please enter a numeric value")
        exit()

    print("Select an operator")
    print("1. Add")  
    print("2. Subtract") 
    print("3. Divide") 
    print("4. Multiply")

    op = input("Enter choice (1/2/3/4): ")

    if op == "1":
        result=add(num1,num2)
        print(f"{num1} + {num2} = {result}")

    elif op == "2":
        result=minus(num1,num2)
        print(f"{num1} - {num2} = {result}")

    elif op == "3":
        result=divide(num1,num2)
        print(f"{num1} / {num2} = {result}")

    elif op == "4":
        result=multiplication(num1,num2)
        print(f"{num1} * {num2} = {result}")

    else:
        print("Invalid operator selected")

    username_input=input("Do you wish to continue the arithmetic? (Y/N): ").lower()
    while True:
        if "Y".lower() == username_input or "N".lower() == username_input:
            break
        else:
            username_input=input("Do you wish to continue the arithmetic? (Y/N): ").lower()
    
    
    if username_input == "N".lower():
        break
    else:
        pass
                






