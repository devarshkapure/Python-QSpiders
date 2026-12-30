# Global variable is created outside function
# We can access it anywhere
# x = 100

# def demo():
#     x=10  #local variable

#     print(x)
#     return x
    
# x=20
# print(demo())
# print(x)



# We can access or modify global variable inside a function using global keyword

x = 100

def demo():
    global y,x,x
    y=50
    x=200

    print(x)
    print(y)
    return x
    
x=20
print(demo())
print(x)