numbers = [1,2,3,4,5]
last_element = numbers[len(numbers)-1]
rotated = [last_element]

for i in range(len(numbers)-1):
    rotated.append(numbers[i])

print(rotated)