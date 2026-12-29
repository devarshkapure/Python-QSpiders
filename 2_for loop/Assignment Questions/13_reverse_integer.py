#Reverse an interger using for loop

n=input("Enter a no: ") # String : "12345"
rev=""

for i in n: 
    rev=i+rev 

rev = int(rev)
print(rev)
print(type(rev))