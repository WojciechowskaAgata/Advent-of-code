list_day2 = []
with open("day2.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day2.append(line.split(","))
#print(list_day2)

#Part one
counter = 0
for i in range(len(list_day2[0])):
    left = int(list_day2[0][i][0:list_day2[0][i].index("-")])
    right = int(list_day2[0][i][list_day2[0][i].index("-")+1::])
    while left <= right:
        left_str = str(left)
        if left_str[0:len(left_str)//2] == left_str[len(left_str)//2::]:
            counter += left
        left +=1
print("First answer:",counter)

