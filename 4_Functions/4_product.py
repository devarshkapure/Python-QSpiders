#Calculate product of multiple numbers

def product(*args):
    prod=1
    for i in args:
        prod *= i
    
    print(prod)

product(20,30,40)