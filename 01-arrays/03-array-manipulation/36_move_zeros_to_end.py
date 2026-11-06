numbers = [0, 1, 0, 3, 12]
non_zero_elements = []
zero_elements = []

for num in numbers:
    if num != 0:
        non_zero_elements.append(num)
    else:
        zero_elements.append(num)

result = non_zero_elements + zero_elements
print(result)

