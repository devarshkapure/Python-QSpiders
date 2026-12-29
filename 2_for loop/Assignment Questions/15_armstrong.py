#pgm to check whether a number is armstrong or not
num = int(input("Enter a number: "))
sum = 0
temp = num
length = len(str(num))

for i in range(len(str(num))):
    digit = temp % 10
    sum += digit ** length
    temp //= 10

if num == sum:
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")