my_list = ["Rekan","Akam","Ahmad","Bryar","Marwan","Amad"]

print("Search through the list using:")
print("1.Indexing")
print("2.String")
print("3.contain")
choice = int(input("Enter your choice: "))
is_found = True
if choice == 1:
    input1 = int(input("search the name(Index)"))
    for i in range(len(my_list)):
        if input1 == i:
            print(f"{my_list[i]} found at index: {i}")
            is_found = False
            break
    if is_found:
        print("NOT FOUND !!")

elif choice == 2:
    input1 = input("search the name(String): ")
    for i in range(len(my_list)):
        if input1.lower() == my_list[i].lower():
            print(f"{input1} found")
            break
    if is_found:
        print("NOT FOUND !!")

elif choice == 3:
    input1 = input("search the name(contain): ")
    if input1 in my_list:
        print("found")
    else:
        print("NOT FOUND !!")
else:
    print("Invalid choice")
