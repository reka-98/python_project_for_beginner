Exit = True
name = input("Enter your name: ")

print(f"this is your name {name} with length {len(name)}")

while Exit:
    print("welcome to slicing operation")
    print("1.select one letter")
    print("2.from to")
    print("3.back slicing mode")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        my_input = int(input("Enter your number: "))
        print(name[my_input])
    elif choice == 2:
        input1 = input("Enter first number: ")
        input2 = input("Enter second number: ")
        print("=======================\n", name[:int(input2)] if input1 == "" else
              name[int(input1):] if input2 == "" else name[int(input1):int(input2)],
              "\n=======================")

    elif choice == 3:
        print("choices ")
        print("1.back slicing")
        print("2.step slicing")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            input1 = input("Enter first number: ")
            input2 = input("Enter second number: ")
            if input1 == "":
                print(name[:int(input2):-1])
            elif input2 == "":
                print(name[int(input1)::-1])
            else:
                print(name[input1:input2:-1])

        elif choice == 2:
            input1 = input("Enter first number: ")
            input2 = input("Enter second number: ")
            input3 = int(input("Enter third number: "))
            if input1 == "":
                print(name[:int(input2):int(input3)])
            elif input2 == "":
                print(name[int(input1)::int(input3)])
            else:
                print(name[int(input1):int(input2):int(input3)])

        else:
            print("please enter a valid choice")
    else:
        print("please enter a valid choice")