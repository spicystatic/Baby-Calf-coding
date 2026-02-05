from random import randint

name = input ('what is your name? ')
response = input ('I\'m thinking of a number between 1 and 100, you only get 8 guesses. Can you guess it?')
number_to_guess = randint(1, 100)

print(name)
print(response)
guesses_taken = 0

while guesses_taken < 8:
    guess = int(input('Take a guess: '))
    guesses_taken += 1

    if guess < 1 or guess > 100:
        print('Your guess is out of range. Please guess a number between 1 and 100.')
    elif guess < number_to_guess:
        print('Your guess is too low.')
    elif guess > number_to_guess:
        print('Your guess is too high.')
    else:
        print(f'Good job, {name}! You guessed my number in {guesses_taken} guesses!')
        break

if guesses_taken == 8:
    print(f'Sorry, {name}. You\'ve used all your guesses.')
