temp = [31, 29, 34, 36, 30]

lowest = temp[0]

for t in temp:
    if t < lowest:
        lowest = t

print("Lowest Temperature:", lowest)
