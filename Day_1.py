import fileinput
dictonary= dict()
for line in fileinput.input(files='./inputs/input_DAY_1.txt'):
    line = line.strip()
    if line in dictonary:
        dictonary[line] += 1
    else:
        dictonary[line] = 1

sorted_dict = dict(sorted(dictonary.items(), key=lambda item: item[1], reverse=True))

ergb = 1
index = 0
for so in sorted_dict:
    if index < 3:
        ergb = ergb * int(so)
        index += 1
print(ergb)