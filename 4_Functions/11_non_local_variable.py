# Non local Variable is used in concept of nested function.

# def outer():
#     x = 10
#     y=30
    
#     def inner():
#         x=15
#         y=40
#         print(x)
#         print(y)
#     inner()
#     print(x)
#     print(y)
# outer()



#inner function variable is modified using 'nonlocal' keyword

def outer():
    x = 10
    y=30
    
    def inner():
        nonlocal x
        x=15
        y=40
        print(x)
        print(y)
    inner()
    print(x)
    print(y)
outer()