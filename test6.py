balance = 0
Exit = True

while Exit:

    print("=== Bank System ==="
          "\n1.show_money"
          "\n2.withdraw_money"
          "\n3.Deposit_money"
          "\n4.Exit"
          "\n===================")
    choice = int(input("Enter you choice: "))

    if choice == 1:
        print(f"Balance: {balance}")
    elif choice == 2:
        money = float(input("Enter you amount: "))
        if money > balance:
            print("Not enough money")
        else:
            balance -= money
            print(f"{money}$ Taken successfully !")
    elif choice == 3:
        money = float(input("Enter you amount: "))
        if money < 0:
            print("You cannot deposit negative or zero money")
        else:
            balance += money
            print(f"{money}$ Added successfully !")
    elif choice == 4:
        Exit = False
    else:
        print("Invalid choice")

print("Thanks for using our Bank System")