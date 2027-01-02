list_day2 = []
with open("day2.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day2.append(line.split())

#PART ONE
depth, horizontal_position = 0, 0
for i in range(len(list_day2)):
    if list_day2[i][0] == "forward":
        horizontal_position += int(list_day2[i][1])
    elif list_day2[i][0] == "down":
        depth += int(list_day2[i][1])
    else:
        depth -= int(list_day2[i][1])
print("First answer:",depth*horizontal_position)

#PART TWO
depth, horizontal_position, aim = 0, 0, 0
for i in range(len(list_day2)):
    if list_day2[i][0] == "forward":
        horizontal_position += int(list_day2[i][1])
        depth += aim*int(list_day2[i][1])
    elif list_day2[i][0] == "down":
        aim += int(list_day2[i][1])
    else:
        aim -= int(list_day2[i][1])
print("Second answer:",depth*horizontal_position)