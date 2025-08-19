N = int(input("Enter a number: "))
A=N
rev = 0

while N > 0:
    rem=N%10
    rev = rev*10+rem
    N //= 10
if(rev==A):
    print("YES")
else:
    print("no")