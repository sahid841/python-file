#calculator
print("Welcome to the calculator")
print("Please enter the first number:")
num1 = float(input())
print("Please enter the second number:")
num2 = float(input())

print("Please enter the operator (+, -, *, /):")
operator = input()

if operator == "+":
    result = num1 + num2
    print("The result is:", result)
elif operator == "-":
    result = num1 - num2
    print("The result is:", result)
elif operator == "*":
    result = num1 * num2
    print("The result is:", result)
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print("The result is:", result)
    else:
        print("Error: Division by zero is not allowed")
        result = None
