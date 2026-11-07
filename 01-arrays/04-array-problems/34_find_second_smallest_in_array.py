numbers = [10, 25, 8, 40, 15]
smallest = numbers[0]
second_smallest = float('inf')

for num in numbers:
    if num < smallest:
        second_smallest = smallest
        smallest = num
    elif num > smallest and num < second_smallest:
        second_smallest = num

print(second_smallest)

