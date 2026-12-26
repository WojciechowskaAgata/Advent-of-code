list_day2 = []
with open("day2.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day2.append(line.strip())

#PART ONE
counter_three, counter_two = 0, 0
id = []
for i in range(len(list_day2)):
    for j in range(len(list_day2[i])):
        if list_day2[i].count(list_day2[i][j]) == 3:
            counter_three +=1
            if list_day2[i] not in id:
                id.append(list_day2[i])
            break
    for k in range(len(list_day2[i])):
        if list_day2[i].count(list_day2[i][k]) == 2:
            counter_two +=1
            if list_day2[i] not in id:
                id.append(list_day2[i])
            break
    
print("First answer:",counter_two*counter_three)


# PART TWO
matching = ""
for i in range(len(id)):
    for j in range(i + 1, len(id)):
        diffrent = 0
        pos = -1
        for k in range(len(id[i])):
            if id[i][k] != id[j][k]:
                diffrent += 1
                pos = k
        if diffrent == 1:
            matching = id[i][:pos] + id[i][pos + 1::]
            break
    if matching != "":
        break
print("Second answer:", matching)
    