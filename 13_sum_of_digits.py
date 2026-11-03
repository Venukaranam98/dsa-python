N = 5832
total = 0

while N>0:
    digit = N%10
    total = total+digit
    N = N//10

print(total)