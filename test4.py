print("=== Welcome to log in account ===")

while True:
    name = input("Please Enter your name: ").lower().strip()
    password = int(input("Please Enter your password: "))

    if name != "rekan" and password != 1234:
        print(" password or name is not correct , try again")
        continue

    print("Please Enter your age: ", end="")
    while True:
        age = int(input())

        if age >= 100:
            print("you are too old")
        elif age <= 0:
            print("you are not born yet")
        elif age < 18:
            print("your are too yong")
        elif  18 <= age < 100:
            break

        print("Try again: ", end="")
    break

print("Welcome to our system")