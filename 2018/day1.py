list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(line.strip())

#part one
result = 0
results = [0]
for i in range(len(list_day1)):
    result += int(list_day1[i])
print(result)

#part two
result = 0
results = [0]
marker = True
while marker:
    for i in range(len(list_day1)):
        result += int(list_day1[i])
        if result in results:
            print(result)
            marker = False
            break
        results.append(result)