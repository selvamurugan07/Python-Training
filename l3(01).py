roll = [101, 105, 102, 108, 103]

search = int(input("Enter roll number: "))

found = False

for i in range(len(roll)):
    if roll[i] == search:
        print("Position:", i)
        found = True
        break

if found == False:
    print("Not found")
