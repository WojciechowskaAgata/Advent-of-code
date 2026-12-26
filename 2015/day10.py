with open("day10.txt","r") as file:
    lines = file.readlines()
r = lines[0]

#part one
def function(input):
    result = ""
    previous = ""
    for i in range(len(input)):
        counter = 0
        if input[i] != previous:
            for j in range(i,len(input)):
                if input[j] == input[i]:
                    counter += 1
                else:
                    break
            result += str(counter)+input[i]
            previous = input[i]
    return result 

for i in range(40):
    r = function(r)
print("First answer:",len(r))

#part two
for j in range(10):
    r = function(r)
print("Second answer:",len(r))
    