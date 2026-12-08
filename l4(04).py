roll = [101, 105, 102, 105, 103, 101]

unique = []

for r in roll:
    if r not in unique:
        unique.append(r)

print("Unique Roll Numbers:", unique)
