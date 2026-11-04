N = 121
original = N
rev_num = 0

while N>0:
    digit= N%10
    rev_num = rev_num*10+digit
    N = N//10

if rev_num == original:
    print("It is a palindrome")
else:
    print("Not a Palindrome")