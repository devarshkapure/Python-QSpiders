# _ _ * _ _
# _ * * * _
# * * * * * 
n=10

for i in range(1,n):
    
    for j in range(n-i-1):
        print(" ",end=" ")
        
    for k in range(i):
        print("*", end=" ")
        
    for l in range(1,i):
        print("*", end=" ")
    
    print()