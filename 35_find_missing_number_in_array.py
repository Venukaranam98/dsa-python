numbers = [1,2,3,5,6]
missing_number = 0

for i in range(1,7):
    if i not in numbers:
        missing_number = i
       

print(missing_number)