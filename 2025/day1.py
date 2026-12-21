list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(line.strip())
print(list_day1)


# PART ONE 
current_point = 50
counter = 0
for move in list_day1:
    change = int(move[1:]) % 100
    if move[0] == "L":
        if current_point - change < 0:
            current_point = 100 - (change - current_point)
        else:
            current_point = current_point - change
    else:
        if current_point + change > 99:
            current_point = 0 + (current_point + change - 100)
        else:
            current_point += change    
        
    if current_point == 0:
        counter += 1
print(counter)

# PART TWO 
current_point = 50
counter = 0
for move in list_day1:
    change = int(move[1:]) % 100
    counter += int(move[1:]) // 100 
    if move[0] == "L":
        if current_point - change < 0:
            if current_point != 0:
                counter += 1
            current_point = 100 - (change - current_point)

        else:
            current_point = current_point - change
    else:
        if current_point + change > 99:
            current_point = 0 + (current_point + change - 100)
            if current_point != 0:
                counter += 1
        else:
            current_point += change    
        
    if current_point == 0:
        counter += 1
print(counter)