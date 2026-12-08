scores = [45, 88, 67, 90, 82]

highest = scores[0]
second = scores[0]

for n in scores:
    if n > highest:
        second = highest
        highest = n
    elif n > second and n != highest:
        second = n

print("Second Highest Score:", second)
