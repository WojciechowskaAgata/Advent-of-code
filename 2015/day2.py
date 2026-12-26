list_day2 = []
with open("day2.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day2.append(line.strip())

#Part one & part two
total, ribbon = 0,0
for i in range(len(list_day2)):
    size = []
    size.append(int(list_day2[i][0:list_day2[i].index("x")]))
    size.append(int(list_day2[i][list_day2[i].index("x")+1:list_day2[i].find("x",list_day2[i].index("x")+1)]))
    size.append(int(list_day2[i][list_day2[i].find("x",list_day2[i].index("x")+1)+1::]))
    wrapping_paper = 2*size[0]*size[1] + 2*size[1]*size[2]+ 2*size[2]*size[0] + sorted(size)[0]*sorted(size)[1]
    total += wrapping_paper
    ribbon += 2*sorted(size)[0]+2*sorted(size)[1]+size[0]*size[1]*size[2]
print("First answer:",total)
print("Second answer:",ribbon)