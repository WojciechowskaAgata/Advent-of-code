list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(line.strip())

#Part one
elves, calories = [], 0
for i in range(len(list_day1)):
    if list_day1[i] != "":
        calories += int(list_day1[i])
    else:
        elves.append(calories)
        calories = 0
print("First answer:",max(elves))

#Part two
result = 0
for i in range(3):
    result += max(elves)
    elves.remove(max(elves))
print("Second answer:",result)