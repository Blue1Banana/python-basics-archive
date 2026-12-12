#! python3
# debugging_coin_toss.py - Debugging a simple (filled with errors) toss guissing game.

import random


guess = ''


def coinToss():
    global guess
    guess = 'Guessing...'
    while guess.strip().lower() not in ('heads', 'tails'):
        print('Guess the coin toss! Enter heads or tails:')
        guess = input().lower().strip()
    print(f"Your guess is {guess}.")


coinToss()


toss = random.randint(0, 1) # 0 is tails, 1 is heads


if toss == 0:
    toss = 'tails'
elif toss == 1:
    toss = 'heads'


if toss == guess:
    print('You got it!')
else:
    print('Nope! Guess again!')
    coinToss()


    if toss == guess:
        print('You got it!')
    else:
        print('Nope. You are really bad at this game.')