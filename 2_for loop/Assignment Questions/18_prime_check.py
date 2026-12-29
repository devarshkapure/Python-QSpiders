#Check whether Number is prime or not

num = int(input("Enter a number: "))
count=0

for i in range(1,num//2):
    if num%i==0:
        count+=1

if count == 1:
    print(num," is a prime no.")
else:
    print(num," is not a prime no.")
        