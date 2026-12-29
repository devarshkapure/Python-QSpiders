#pgm to print product of individual digits

num= int(input("Enter a number: "))
temp=0
prod=1

for i in range(len(str(num))):
    temp=num%10
    prod*=temp
    num//=10

print(prod)
    