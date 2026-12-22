"""
this is a practice about func and def
"""

import string, random as r

my_list = ["Rekan","Akam","Ahmad","Bryar","Haryad","Hani"]


# ---------------------------------
def my_split(text):
    text = text.split(", ")

    return text

def my_join(lst):
    text = ", ".join(lst)

    return text

def encrypting(lst):
    chars = string.punctuation + string.ascii_letters + string.digits + " "
    r.shuffle(chars)
    key = chars

    for i in range(len(lst)):
        letter = lst[i]
        for j in range(len(letter)):
            index = chars.index(letter[j])
            print(key[index], end="")
        print(end=" ")

def my_map(lst):
    new_lst = list(map(encrypting, lst)).split(" ")
    return new_lst

def my_enumerate(lst):
    for index, ele in enumerate(lst):
        print(f"{ele} at index {index}")

def my_sort(lst):
    return lst.sort()

def combine(lst):
    new_lst = input("Enter new elements: ").split(",")
    return lst + new_lst

def repeating(lst):
    return lst * int(input("Enter your times"))

def reversing(lst):
    return reversed(lst)

Exit = True
def exit():
    return False

print("===== Welcome to function =====")

while Exit:
    print("""                                                                     
    1. split()
    2. join()
    3. map()
    4. enumerate()
    5. combining()
    6. repeating()
    7. reverse()
    8. sort() 
    9. exit()
    """)
    choice = int(input("choose one: "))

    match choice:
        case 1: print(my_split(my_join(my_list)))
        case 2: print(my_join(my_list))
        case 3: print(my_map(my_list))
        case 4: my_enumerate(my_list)
        case 5: combine(my_list)
        case 6: repeating(my_list)
        case 7: reversing(my_list)
        case 8: my_sort(my_list)
        case 9: Exit = exit()
        case _: print("Invalid !!")

print("---------------------------------")
print("Thank you, see you soon")




