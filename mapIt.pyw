#! python3
# mapIt.py - Open and address map on the browser using the command line or clipboard.

import webbrowser, pyperclip, sys 

if len(sys.argv) > 1:
    # Get address form command line
    address = ' '.join(sys.argv[1:])
else:
    # Get address from clipboard
    address = pyperclip.paste()

# open the site of the map
webbrowser.open('https://www.google.com/maps/place/' + address)