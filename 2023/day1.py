list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(line.strip())
print(list_day1)

#Part one
result = 0
for i in range(len(list_day1)):
    numbers = []
    for j in range(len(list_day1[i])):
        if list_day1[i][j].isdigit():
            numbers.append(list_day1[i][j])
    if len(numbers) > 1:
        number = int(numbers[0])*10 + int(numbers[-1])
        result += number
    else:
        result += int(numbers[0])*10 + int(numbers[0])
print("First answer:",result)

#Part two
numbers_dict  = {"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9}
result = 0
for i in range(len(list_day1)):
    numbers, numbers2 = [], []
    for key in numbers_dict.keys():
        for z in range(0,len(list_day1[i])-len(key)+1,1):
            if list_day1[i][z:z+len(key)] == key:
                numbers.append([z,numbers_dict[key]])
    for j in range(len(list_day1[i])):
        if list_day1[i][j].isdigit():
            numbers.append([j,list_day1[i][j]])
    for k in range(len(sorted(numbers))):
        numbers2.append(sorted(numbers)[k][1])
    if len(numbers2) > 1:
        number = int(numbers2[0])*10 + int(numbers2[-1])
        result += number
    else:
        result += int(numbers2[0])*10 + int(numbers2[0])
print("Second answer:",result)