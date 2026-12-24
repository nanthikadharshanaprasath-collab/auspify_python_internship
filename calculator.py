def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mult(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return "Cannot divide by zero"
    return x / y

print("enjoy the help with this calculator and type 'exit' to stop")
print("give two numbers to calculate")

while True:
    x = input("\nEnter 1st number or exit: ")
    if x == "exit":
        print("calculator closed successfully")
        break

    y = input("Enter 2nd num: ")

    x = float(x)
    y = float(y)

    print("which operation you want +,-,*,/")
    operation = input().strip()

    if operation == '+':
        print(add(x, y))
    elif operation == '-':
        print(sub(x, y))
    elif operation == '*':
        print(mult(x, y))
    elif operation == '/':
        print(div(x, y))
    else:
        print("Invalid operation")
