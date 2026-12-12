#! python3
# commaImplementer.py - Matches commas every 3 digits.

# TODO: Import re and pyperclip.
import re, pyperclip

# TODO: Create regex.
numberRegex = re.compile(r'''(
    \d{1,3}(,\d{3})*
    )''', re.VERBOSE)

# TODO: Get the text from clipboard.
raw_text = str(pyperclip.paste())
text = re.sub(r'[\n\r]*', '', raw_text)

# TODO: Create a list for matches.
matches = []

# TODO: Go through the matched groups in the text then add them to the list of matches.
for groups in numberRegex.findall(text):
    matches.append(groups[0])
# TODO: Make sure the list is not empty before you copy the matches to clipboard then display the matches to the console.
if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('printed to clipboard: \n' + '\n'.join(matches))
else:
    print('No numbers were found.')
