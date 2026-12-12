#! python3
# madLibs.py - read a file, perform regex then store the result into a new file.

import re

# create regex for the words to be replaced
wordsRegex = re.compile(r'ADJECTIVE|NOUN|ADVERB|VERB')

# get the user input
def replaceWords(match):
    word_type = match.group()
    return input(f"Enter a {word_type.lower()}:\n")

new_text = wordsRegex.sub(replaceWords, file_text)

# create another file to store the new text in
new_file = open('example_new', 'w')
new_file.write(new_text + '\n')
new_file.close()
new_file = open('example_new')
read_file = new_file.read()
print(read_file)
new_file.close()
