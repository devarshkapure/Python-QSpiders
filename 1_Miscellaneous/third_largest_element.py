lst = [10, 50, 20, 40, 30, 60, 90, 100]

largest = lst[0] #10
second = lst[0]  #10
third = lst[0]

for i in lst:               #i=10           #i=50
    if i > largest:         #10>10          #50>10
        third = second
        second = largest                    #sec=10
        largest = i                         #lar=50

    elif i > second and i != largest:       #50>10 and 50!=50
        third = second 
        second = i
        
    elif i > third and i != second and i!=largest:
        third = i

if third == float('-inf'):
    print("Third largest does not exist")
else:
    print("Third largest:", third)