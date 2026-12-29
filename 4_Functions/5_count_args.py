# Count number of arguments passed in a function

def count_args(*args):
    count=0
    for i in args:
        count+=1
    
    print(count)
    
count_args(10,20,30,40,"devarsh")