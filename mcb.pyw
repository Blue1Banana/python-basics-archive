#1 python3
# mcb.pyw - Saves and loads piecses of text to the clipboard
# Usage: py.exe mcb.pyw save <keyword> - Saves clipboard to keyword
#        py.exe mcb.pyw <keyword> - Loads keyword to clipboard
#        py.exe mcb.pyw list - loads all keywords to clipboard
#        py.exe mcb.pyw delete <keyword> - Deletes a keyword from the shelf
#        py.exe mcb.pyw clear - Deletes all keywords

# import the required modules to copy-paste, read command line and create shelf files
import pyperclip, sys, shelve

# create a shelf file for the clipboard
mcbShelf = shelve.open('mcb')
print(sys.argv)
# TODO: Save clipboard content
if len(sys.argv) == 3:
    command = sys.argv[1].lower()
    keyword = sys.argv[2]
    if command == 'save':
        mcbShelf[keyword]= pyperclip.paste()
        print(f"Saved clipboard to: {keyword}.")
    elif command == 'delete':
        if keyword in mcbShelf:
            del mcbShelf[keyword]
            print(f"Deleted: {keyword}.")
        else:
            print(f"Error: {keyword} not found.")
    else:
        print("Command not recognized or keyword not found.")
elif len(sys.argv) == 2:
    command = sys.argv[1].lower()
    if command == 'clear':
        mcbShelf.clear()
    elif command == 'list':
        pyperclip.copy(str(list(mcbShelf.keys())))
        print('List of keywords copied to clipboard.')
        print('clipboard has been cleared.')
    elif command in mcbShelf:
        pyperclip.copy(mcbShelf[command])
        print(f"{command}'s content copied to clipboard.")
    else:
        print("Command not recognized or keyword not found.")



mcbShelf.close()
