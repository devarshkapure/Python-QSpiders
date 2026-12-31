class Calculator:

    # Constructor
    def __init__(self, a, b):
        self.a = a
        self.b = b
        
        self.add()

    # Addition method
    def add(self):
        print("Addition:", self.a + self.b)

    # Subtraction method
    def sub(self):
        print("Subtraction:", self.a - self.b)


# Creating object
obj = Calculator(20, 10)


obj.a = 15
# Calling methods
obj.add()
obj.sub()