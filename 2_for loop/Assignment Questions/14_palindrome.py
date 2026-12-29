#Check whether number is paloindrome or not
num = int(input("Enter a number: "))

rev = 0
temp = num

for i in range(len(str(num))):
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

if num == rev:
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")