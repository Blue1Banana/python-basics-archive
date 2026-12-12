#! python3
# strongPasswordDetector.py - Detect strong passwords that is 8 letters or more and contain both lowercase and uppercase characters and a one digit atlease

# TODO: Import re and pyperclip
import re, pyperclip

# TODO: Write a function that uses regex to check for strong passwords
def strongPasswordDetector(text):
    # TODO: a strong password must be 8 chars long and has upper and lower case letters and one digit or more
    passwordRegex = re.compile(r'((?=.*[a-z])(?=.*[A-Z])(?=.*\d).[^\s]{8,})')
    matches = passwordRegex.finditer(text)
    passwords = [match.group() for match in matches]
    if passwords:
        pyperclip.copy('\n'.join(passwords))
        return '\n'.join(passwords)
    else:
        return 'No strong passwords were detected.'


raw_text = str(pyperclip.paste())


print(strongPasswordDetector(raw_text))
