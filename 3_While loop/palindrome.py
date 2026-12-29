# pgm to check whether number is palindrome or not

num = int(input("Enter a number: "))
temp=num
rev=0

while temp !=0:
    rem = temp%10
    rev=rev*10+rem
    temp//=10
    
if rev == num:
    print("Palindrome number")
else:
    print("Not a palindrome")
    
    