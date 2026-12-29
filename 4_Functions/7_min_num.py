#pgm to find minimum number from arguments without using min()

def min_num(*args):
    min=args[0]
    for i in args:
        if i<min:
            min=i

    print(min)

min_num(40,30,10,20,True)