group = ["Akam", "Ahmad", "Rekan"]

search = "Rekan"

for i in range(len(group)):
    if search == group[i]:
        print("found at index: ", group.index(search))

