#Read N, Print sum of digit in N. with while loop
n=int(input("Enter the number:" ))
count=0
rem=0
while (n>=0):
    rem=n%10
    count=count+rem
    n=n//10
print("sum of digit",count)
