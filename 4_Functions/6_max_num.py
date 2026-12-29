# pgm to find maximum number for arguments without max()

def max_num(*args):
    max=args[0]
    for i in args:
        if i>max:
            max=i
    
    print(max)
    
max_num(10,40,30,80,True,False)