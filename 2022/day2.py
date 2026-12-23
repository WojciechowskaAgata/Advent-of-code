list_day2 = []
with open("day2.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day2.append(line.split())
print(list_day2)

#PART ONE
score = 0
points = {"X":1,"Y":2,"Z":3}
for i in range(len(list_day2)):
    score += points[list_day2[i][1]]
    if (list_day2[i][0] == "A" and list_day2[i][1] == "X") or (list_day2[i][0] == "B" and list_day2[i][1] == "Y") or (list_day2[i][0] == "C" and list_day2[i][1] == "Z"):
        score+=3
    elif (list_day2[i][0] == "A" and list_day2[i][1] != "Z") or (list_day2[i][0] == "C" and list_day2[i][1] != "Y") or (list_day2[i][0] == "B" and list_day2[i][1] != "X"):
        score += 6
print("First answer:",score)

#PART TWO
# "X" - lose
# "Y" - draw
# "Z" - win
score = 0
points = {"X":1,"Y":2,"Z":3}
for i in range(len(list_day2)):
    if list_day2[i][1] == "X":
        if list_day2[i][0] == "A": score += points["Z"]
        elif list_day2[i][0] == "B": score += points["X"]
        else: score += points["Y"]
    elif list_day2[i][1] == "Y":
        score += 3
        if list_day2[i][0] == "A": score += points["X"]
        elif list_day2[i][0] == "B": score += points["Y"]
        else: score += points["Z"]
    else:
        score += 6
        if list_day2[i][0] == "A": score += points["Y"]
        elif list_day2[i][0] == "B": score += points["Z"]
        else: score += points["X"]
print("Second answer:",score)