# C = 5/9 * (F-32)

print("=== Temperature Convert System ===")

choice = input("What conversion do you want (Fahrenheit / Celsius) ? : ")

if choice == "f" or choice == "fahrenheit":
    Celsius = float(input("Enter your Celsius: "))
    result = (Celsius * 9 / 5) + 32
    print(f"you temperature with Fahrenheit is : {result:.2f} F°")

elif choice == "c" or choice == "celsius":
    fahrenheit = float(input("Enter your fahrenheit: "))
    result = (5/9) * (fahrenheit - 32)
    print(f"your temperature is: {result:.2f} C° ")
else:
    print("NOT VALID !!")
