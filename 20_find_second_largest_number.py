numbers = [10, 25, 8, 40, 15]
largest = 0
second_largest = 0

for num in numbers:
    if num>largest:
        second_largest = largest
        largest = num
        

print(second_largest)