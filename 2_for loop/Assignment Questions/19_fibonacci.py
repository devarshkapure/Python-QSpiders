#pgm to print fibonacci series

n = int(input("Enter ending number: "))
a=0
b=1
c=0

print(a,b,sep=" ",end=" ")

for i in range(n-2):
    c=a+b
    print(c,end=" ")
    a=b
    b=c
    
