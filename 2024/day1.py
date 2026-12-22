list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day1.append(line.split())

def groups(data):
    left_list, right_list = [], []
    for i in range(len(data)):
        left_list.append(int(data[i][0]))
        right_list.append(int(data[i][1]))
    return [left_list,right_list]

#PART ONE 
distance = 0
l_l,r_l = groups(list_day1)[0], groups(list_day1)[1]
while len(l_l) > 0:
    distance += abs(min(l_l)-min(r_l))
    l_l.remove(min(l_l))
    r_l.remove(min(r_l))
print("First answer:",distance)

#PART TWO
dictionary = {}
l_l,r_l = groups(list_day1)[0], groups(list_day1)[1]
for i in range(len(l_l)):
    for j in range(len(r_l)):
        if r_l[j] == l_l[i]:
            if l_l[i] in dictionary:
                dictionary[l_l[i]] += 1
            else:
                dictionary[l_l[i]] = 1
    if l_l[i] in dictionary:
        dictionary[l_l[i]] *= l_l[i]

result = 0
for value in dictionary.values():
    result += value
print("Second answer:",result)