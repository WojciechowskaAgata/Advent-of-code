list_day5 = []
with open("day5.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day5.append(line.strip())

def nice_sting(text):
    vowels_counter = 0
    vowels = ["a","e","i","o","u"]
    for i in range(len(text)):
        if text[i] in vowels:
            vowels_counter+=1
    if vowels_counter < 3:
        return False
    double_letter = 0
    for i in range(1,len(text),1):
        if text[i] == text[i-1]:
            double_letter = 1
    if double_letter == 0:
        return False
    o = ["ab","cd","pq","xy"]
    for i in range(len(text)):
        if text[i:i+2] in o:
            return False
    return True

# part one
counter = 0
for i in range(len(list_day5)):
    if nice_sting(list_day5[i]):
        counter+=1
print("First answer:",counter)