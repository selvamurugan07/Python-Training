numbers = [12, 7, 9, 20, 5, 8]

even = 0
odd = 0

for n in numbers:
    if n % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even Count:", even)
print("Odd Count:", odd)
