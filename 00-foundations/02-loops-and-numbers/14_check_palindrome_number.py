n = 121
original = n
rev_num = 0

while n > 0:
    digit = n % 10
    rev_num = rev_num * 10 + digit
    n = n // 10

if rev_num == original:
    print("It is a palindrome")
else:
    print("Not a palindrome")

