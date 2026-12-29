#Pgm to print sum of individual digits of a given number

n=input("Enter a number: ")
total=0

for i in n:
    total = total + int(i)
    
print(total)