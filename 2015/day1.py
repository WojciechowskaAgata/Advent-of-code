with open("day1.txt", "r") as file:
    lines = file.readlines()
    
#Part one
floor = 0
for i in range(len(lines[0])):
    if lines[0][i] == "(": floor +=1
    else: floor -=1
print("First answer:",floor)

floor, p = 0, 1
for j in range(len(lines[0])):
    if lines[0][j] == "(": floor +=1
    else: floor -=1
    if floor == -1:
        print("Second answer:",p)
        break
    p +=1