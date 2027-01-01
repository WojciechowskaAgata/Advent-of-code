import math 

list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(int(line))
print(list_day1)

# PART ONE
total = 0
for i in range(len(list_day1)):
    total += math.floor(list_day1[i]/3)-2
print("First answer:",total)

#PART TWO
total2 = 0
for i in range(len(list_day1)):
    while math.floor(list_day1[i]/3)-2 > 0:
        total2 += math.floor(list_day1[i]/3)-2
        list_day1[i] = math.floor(list_day1[i]/3)-2
print("Second answer:",total2)