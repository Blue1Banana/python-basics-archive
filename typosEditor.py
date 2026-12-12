#! python3
# typoEditor.py - Find common typos

# TODO: Import re and pyperclip modules
import re, pyperclip

# TODO: Save the pasted text into a variable
raw_text = str(pyperclip.paste())

# TODO: Get the duplicate words and remove them - Hint: re.sub()
text = re.sub(r'(\b\w+)\s\1+', r'\1', raw_text)

# TODO: Get the multiple spaces and remove them
text = re.sub(r'(\s)\1+', r'\1', text)

# TODO: Get the duplicate signs and remove them
text = re.sub(r'([.!?,])\1+', r'\1', text)

# TODO: Copy the modified text to the clipboard and display a message

if len(raw_text) > 0:
    pyperclip.copy(text)
    print('Copied to clipboard: \n' + text)
else:
    print('No text was detected.')
