#! python3
# regexSearch.py - opens all .txt files in a folder and searches for any
# line that matches a user-supplied regular expression.

import os, re


# TODO: get the user input and make sure it is not an empty string
user_input = input('Search: ')

# TODO: use an if statement to check if the input is not empty
if not user_input.strip():
    print('Search cannot by empty.')
else:
    try:
        # TODO: user re.compile to get the regex of the inputted text
        userRegex = re.compile(user_input, re.I)
        # TODO: use a for loop to go through the .txt files in the cwd (os.listdir())
        for filename in os.listdir('.'):
            if filename.endswith('.txt'):
                with open(filename, 'r') as f:
                    for line in f:
                        if userRegex.search(line):
                            print(f"{filename}: {line.strip()}\n")
    except re.error:
        print('Invalid regular expression entered.')
