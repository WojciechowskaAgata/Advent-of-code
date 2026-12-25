list_day2 = []
with open("day2.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day2.append(line.split(","))
#print(list_day2)

# Part two
counter2 = 0
for i in range(len(list_day2[0])):
    left = int(list_day2[0][i][0:list_day2[0][i].index("-")])
    right = int(list_day2[0][i][list_day2[0][i].index("-")+1::])
    while left <= right:
        left_str = str(left)
        for p in range(1, len(left_str) // 2 + 1):
            if len(left_str) % p == 0 and left_str[:p] * (len(left_str) // p) == left_str:
                counter2 += left
                break
        left += 1
print("Second answer:", counter2)