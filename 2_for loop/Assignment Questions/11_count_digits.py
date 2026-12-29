#pgm to count number of digits in a number
n = int(input("Enter a number: "))
count = 0

for i in range(len(str(n))):
    count += 1

print("Number of digits:", count)