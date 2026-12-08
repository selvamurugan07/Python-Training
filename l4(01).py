numbers = [10, 15, 22, 7, 8, 9]

even = []
odd = []

for n in numbers:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)

print("Even Numbers:", even)
print("Odd Numbers:", odd)
