#pgm to find greatest digit in the number

num = abs(int(input("Enter a number: "))) #4562
max = num%10   # max=2

for i in range(len(str(num))): 
    temp = num%10 #4
    if(temp>max):#4>6
        max=temp #max=6
    num//=10 #4
    
print(max)