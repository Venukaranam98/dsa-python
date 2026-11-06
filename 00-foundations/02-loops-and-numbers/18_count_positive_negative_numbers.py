numbers = [10, -5, 8, -2, 0, 7, -9]
positive = 0
negative = 0

for num in numbers:
    if num > 0:
        positive = positive + 1
    elif num < 0:
        negative = negative + 1
    else:
        print("Zero")

print("Positive:", positive)
print("Negative:", negative)

