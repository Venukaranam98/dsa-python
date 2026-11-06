numbers = [10,20,30,20,40,10,50]
duplicate_elements = []
unique_elements = []

for num in numbers:
    if num not in unique_elements:
        unique_elements.append(num)
    elif num in unique_elements:
        duplicate_elements.append(num)
print(unique_elements)