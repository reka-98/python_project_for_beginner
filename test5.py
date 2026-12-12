print("** ==== CALCULATOR ==== **")
num1 = float(input("Enter your number 1: "))
num2 = float(input("Enter your number 2: "))

operator = input("Choice an operator (+ - * / %): ")

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
elif operator == "%":
    result = num1 % num2
else:
    print("INVALID OPERATOR")

print(f"your result is: {result:.2f}")