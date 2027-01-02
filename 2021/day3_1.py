list_day3 = []
with open("day3.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day3.append(line.strip())

zero, one = {}, {}
for i in range(len(list_day3)):
    for j in range(len(list_day3[i])):
        if list_day3[i][j] == "0":
            if j in zero:
                zero[j] += 1
            else:
                zero[j] = 1
        else:
            if j in one:
                one[j] +=1
            else:
                one[j] =1

gamma_rate, epsilon_rate = "", ""


for i in range(len(list_day3[0])):
    if zero[i] > one[i]:
        gamma_rate += "0"
        epsilon_rate += "1"
    else:
        gamma_rate += "1"
        epsilon_rate += "0"


print("First answer:", int(gamma_rate,2)*int(epsilon_rate,2))