list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(int(line.strip()))

result = 0
for i in range(1,len(list_day1),1):
    if list_day1[i] > list_day1[i-1]:
        result +=1
print("First answer:",result)

result = 0
windows = [[],[],[]]
for i in range(0,3,1):
    if i == 0:
        windows[0].append(list_day1[i])
    elif (i == 1):
        windows[0].append(list_day1[i])
        windows[1].append(list_day1[i])
    else:
        windows[0].append(list_day1[i])
        windows[1].append(list_day1[i])
        windows[2].append(list_day1[i])

previous = sum(windows[0])
windows[0] = []
for i in range(3,len(list_day1),1):
    if len(windows[0]) != 3:
        windows[0].append(list_day1[i])
        windows[1].append(list_day1[i])
        windows[2].append(list_day1[i])
    if len(windows[1]) == 3:
        if sum(windows[1]) > previous:
            result +=1
        previous = sum(windows[1])
        windows[1] = []
    elif len(windows[2]) == 3:
        if sum(windows[2]) > previous:
            result +=1
        previous = sum(windows[2])
        windows[2] = []     
    else:
        if sum(windows[0]) > previous:
            result +=1
        previous = sum(windows[0])
        windows[0] = []     
print("Second answer:",result)
    
