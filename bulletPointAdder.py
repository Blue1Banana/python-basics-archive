#! Python3
# bulletPointAdder.py - Adds Wikipedia bullet points to the start
# or each line of the text on the clipboard

import pyperclip

text = pyperclip.paste()

# TODO: Seperate lines and add stars
lines = text.split('\n')
for i in range(len(lines)): # Loop through all indexes in "lines" list
    lines[i] = '* ' + lines[i] # Add a star to each string in "lines" list

text = '\n'.join(lines)

pyperclip.copy(text)
