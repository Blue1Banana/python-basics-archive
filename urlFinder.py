#! python3
# urlFinder.py - captures url addresses that begins with http:// or https:// on clipboard

# TODO: import re and pyperclip
import pyperclip, re

# TODO: catch the url addresses

urlRegex = re.compile(r'https?://\S*[a-zA-Z0-9/]')

# TODO: get text from clipboard

raw_text = str(pyperclip.paste())
text = re.sub(r'[\n\r]+', '', raw_text)
catches = []

for groups in urlRegex.findall(text):
    raw_groups = groups.rstrip('.,!?')
    catches.append(raw_groups)

# TODO: return text to clipboard

if len(catches) > 0:
    pyperclip.copy('\n'.join(catches))
    print('Copied to clipboard: ')
    print('\n'.join(catches))
else:
    print('No URL addresses were found.')
