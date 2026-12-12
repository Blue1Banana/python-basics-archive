#! python3
# removeSensitive.py - Remove sensitive information such as id or credit card numbers

# TODO: Import re and pyperclip modules
import re, pyperclip

# TODO: create regex for id number
idRegex = re.compile(r'784[-|\s|\.]?\d{4}[-|\s|\.]?\d{7}[-|\s|\.]?\d')

# TODO: create regex for credit card number
creditCardRegex = re.compile(r'\d{4}[\s|-|\.]?\d{4}[\s|-|\.]?\d{4}[\s|-|\.]?\d{4}')

# TODO: get the text from clipboard
raw_text = str(pyperclip.paste())
text = re.sub(r'[\n\r]+', '', raw_text)

# TODO: create a list to store the matches (what if we need to seperate id and cc numbers?: use dict)
matches = {
  "id": [],
  "credit_card": [],
}

# TODO: create a for loop to go through the match groups for id regex the save them in the list
for groups in idRegex.findall(text):
    matches["id"].append(groups)

# TODO: create a for loop to go through the match groups for the credit card regex and save them in the list
for groups in creditCardRegex.findall(text):
    matches["credit_card"].append(groups)

# TODO: create a for loop to get the items in the match list to remove them from the original text using re.sub() and save that into a variable named 'censored_text'
censored_text = raw_text
for match in matches["id"]:
    censored_text = re.sub(str(match), 'CENSORED', censored_text)
for match in matches["credit_card"]:
    censored_text = re.sub(str(match), 'CENSORED', censored_text)
# TODO: copy the censored text to the clipboard and display the censored text on the console
if len(matches.values()) > 0:
    pyperclip.copy(censored_text)
    print('Copied to clipboard: \n', censored_text)
else:
    print('No ID or credit card numbers were found.')
