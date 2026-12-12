#! python3
#! nakamoto.py - Search for names that ends with Sakamoto

# TODO: Imoprt re and pyperclip
import re, pyperclip

# TODO: Create regex for names
nameRegex = re.compile(r'''(
    [A-Z]([a-zA-Z])*           # First name that starts with a capital letter
    \s                         # Space
    (Nakamoto)                 # Last name must be Nakamoto
    )''', re.VERBOSE)

# TODO: Save the text from the clipboard in a variable
raw_text = str(pyperclip.paste())
text = re.sub(r'[\n\r]+', '', raw_text)

# TODO: Create a list for the matched groups of names
names = []

# TODO: Go through the matched regex groups and add them to the list
for groups in nameRegex.findall(text):
    names.append(groups[0])

# TODO: Make sure the list isn't empty before you copy the content to clipboard and display a message in the clipboard
if len(names) > 0:
    pyperclip.copy('\n'.join(names))
    print('Copied to clipboard: \n' + '\n'.join(names))
else:
    print('No Nakamotos were found.')
