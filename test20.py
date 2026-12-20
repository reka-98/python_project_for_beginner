lst = input().split(",")

new_list = []
a = 0
for i in range(len(lst)):
    if len(lst[i]) > 5:
        new_list.append(lst[i]) # you can't use -> new_list[a] = lst[i]  the func append() is wanted
        a += 1
print(new_list)
