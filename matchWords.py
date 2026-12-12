#! python3
#! matchWords.py - Match specific words

# TODO: Import re and pyperclip
import re, pyperclip

# TODO: Create regex for the words to be matched and make it case insensitive
wordRegex = re.compile(r'''(
    (Alice|Bob|Carol)           # First matched word
    \s                          # space
    (eats|pets|throws)          # Second matched word
    \s                          # space
    (apples|cats|baseballs)     # Third matched word
    \.                          # dot
    )''', re.VERBOSE | re.IGNORECASE)

# TODO: Get text from clipboard and create a list
text = str(pyperclip.paste())
words = []

# TODO: Go through the matched groups in the text and add them to the list
for groups in wordRegex.findall(text):
    words.append(groups[0])

# TODO: Check the list then copy the content to clipboard and add a message
if len(words) > 0:
    pyperclip.copy('\n'.join(words))
    print('Copied to clipboard: \n' + '\n'.join(words))
else:
    print('There is no matched words.')
