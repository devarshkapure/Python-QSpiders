from random import randint

num = randint(1,50)
count = 0

while True:
    un = eval(input('Guess a number between 1 to 50: '))

    if un == num:
        count+=1
        print(f'You won the game!!! Number was {num}. You guessed the number in {count} attempts.')
        break
        
    elif un < num:
        print('Try bigger number')
        count+=1

    elif un > num:
        print('Try smaller number')
        count+=1