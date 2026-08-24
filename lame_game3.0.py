# -*- coding: utf-8 -*-
"""
Created on Sun Aug 23 16:46:03 2026

@author: 17175
"""

import random
#Configuration
#The ranges maximum number
max_number = 10
#pick the random target number
target = random.randint(1, max_number)
#Let the player guess
guess = int(input(f'Guess a number between 1 and {max_number}:  '))
#keep track of the number of guesses
num_guesses = 1
while guess != target:
    guess = int(input('Nope! Guess again.'))
    num_guesses = num_guesses + 1
    
#Display the final number of guesses
print(f'That took you {num_guesses} guesses.')

if num_guesses < 3:
    print('You must be psychic')
elif num_guesses < 6:
    print('Not bad.')
elif num_guesses < 8:
    print('Your persistence paid off....eventually.')
else:
    print('That is truly pathetic')