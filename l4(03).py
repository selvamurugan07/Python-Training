python = ["Asha", "Ravi", "Meena", "Karan"]
ai = ["Meena", "Divya", "Ravi"]

both = []

for name in python:
    if name in ai:
        both.append(name)

print("Students in Both Clubs:", both)
