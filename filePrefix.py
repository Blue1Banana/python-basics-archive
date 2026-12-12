#! python3
# filePrefix.py - Adds a specified prefix at the starr of a filename.

# TODO: Import the appropriate modules
import shutil, os

# TODO: Specify the prefix in a variable or let the user specify it with an input.
prefix = "spam_"

# TODO: Create the filename regex.

# TODO: Create some .txt files (don't forget to close them).
if not os.path.exists('spam_PrefixFiles'):
    os.makedirs('spam_PrefixFiles')
os.chdir('spam_PrefixFiles')
os.getcwd()

text_file = open('example.txt', 'w')
text_file.write('First example text.')
text_file.close()

text_file = open('example2.txt', 'w')
text_file.write('Second example text.')
text_file.close()

for i in range(3, 6):
    text_file = open('example%s.txt' % (i), 'w')
    if i == 3:
        text_file.write('%srd example text.' % (i))
    else:
        text_file.write('%sth example text.' % (i))
    text_file.close() 

# TODO: Loop through the newly created files in the newly created directory.

for filename in os.listdir('.'):
    print(filename)

    # TODO: Make sure that the file ends with .txt or else continue.
    if filename.endswith('.txt') and not filename.startswith(prefix):
        # TODO: Display the filename befoee changes were made.
        print(filename)

        # TODO: Use a variable to store the prefix and the filename together then use shutil.rename() to rename the file in the same loop.
        prefix_filename = prefix + filename
        abs_cwd = os.path.join('.')
        abs_prefix = os.path.join(abs_cwd, prefix_filename)
        abs_filename = os.path.join(abs_cwd, filename)
        shutil.move(abs_filename, abs_prefix)
        # TODO: Display filename after changes were made.
        print(prefix_filename)