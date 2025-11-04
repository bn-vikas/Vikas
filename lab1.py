#program to check number is fibonacci or not
n=int(input("Enter a number"))
a=0
b=1
while b<n:
    c=a+b
    a=b
    b=c
if b==n or a==n:
    print(n," is fibonic number")
else:
    print(n," is not a fibonic number")
