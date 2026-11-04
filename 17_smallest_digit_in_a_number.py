N = 58392
smallest = 9

while N>0:
    digit = N%10
    if digit<smallest:
        smallest = digit
    N = N//10

print(smallest)