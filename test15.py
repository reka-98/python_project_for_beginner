store = []
price = []
print("Welcome to the market")
print("pick up your items (q or quit)")
while True:

    item = input("Enter your item: ")
    money = float(input("Enter the money: "))
    store.append(item)
    price.append(money)
    exit1 = input("Would you like to exit the market? (y/n)")
    if exit1 == "y":
        break
total = 0
for i in range(len(price)):
    total += price[i]

print("==== Items ====")
for i in range(len(store)):
    print(f"|{store[i]:<8}", end="")
print()
for i in range(len(store)):
    print(f"|{f"{round(price[i],2)}":<8}", end="")
print()
print("===============")
print("total: ", total)