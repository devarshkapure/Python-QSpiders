#pgm to find first and last digit of a given number

num = int(input("Enter a number: "))

last = num%10
first = num

for i in range(len(str(num))-1):
    first //= 10
    
print("First digit: ", first)
print("Last digit: ", last)