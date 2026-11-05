numbers = [10, 20, 30, 20, 40, 10, 50]

duplicate_elements = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):

        if numbers[i] == numbers[j]:

            if numbers[i] not in duplicate_elements:
                duplicate_elements.append(numbers[i])
                print(numbers[i])