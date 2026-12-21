print("Welcome to the Daily Expense Tracker!")

expense = []
print()

Exit = True
while Exit:
    print("""Menu:
1. Add a new expense
2. View all expenses
3. Calculate total and average expense
4. Clear all expenses
5. Exit""")
    choice = int(input("choose one: "))

    if choice == 1:
        money = float(input("Enter your amount: "))
        expense.append(money)
        print("Expense added successfully!")

    elif choice == 2:
        if not expense:
            print("No expenses recorded yet.")
        else:
            print("Your expenses: ")
            for i in range(len(expense)):
                print(f"{i+1}. {expense[i]:g}")
    elif choice == 3:
        my_sum = 0
        for num in expense:
            my_sum += num
        average = my_sum / len(expense)
        print(f"Total expenses:{my_sum:g}$", )
        print(f"Average expense: {average}%")
    elif choice == 4:
        expense.clear()
    else:
        print("Invalid choice. Please try again.")
        continue
    if input("Try again? :") != "y":
        Exit = False

print("Exiting the Daily Expense Tracker. Goodbye!")