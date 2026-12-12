#! python
# strip_mimic.py - mimic the behavoir of the strip() method for string

import re, pyperclip

# TODO: create a function that takes a text argument and another argument which specifies the character that should be removed from the text

def mimicStrip(text, char=''):
    # TODO: check if char is empty
    if char:
        # TODO: create regex that take the specified char from both ends
        regex = re.compile(f"[^{re.escape(char)}]")
    else:
        # TODO: create regex that take whitespace from both ends
        regex = re.compile(r'\S.*\S')
    textRegex = re.compile(regex)
    matches = textRegex.finditer(text)
    results = [match.group() for match in matches]
    if len(results) > 1:
        pyperclip.copy(''.join(results))
        return ''.join(results)
    else:
        return 'No extra whitespace were found.'

raw_text = pyperclip.paste()

print(mimicStrip(raw_text))
