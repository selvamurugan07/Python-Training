sensor = [12, -5, 8, -1, 20]

for i in range(len(sensor)):
    if sensor[i] < 0:
        sensor[i] = 0

print("Updated Readings:", sensor)
