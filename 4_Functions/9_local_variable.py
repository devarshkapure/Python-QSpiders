# Local variable is declared inside a function only.
# If you want to access outside the function use return keyword

def demo():
    x=10  #local variable
    print(x)
    return x
    
print(demo())