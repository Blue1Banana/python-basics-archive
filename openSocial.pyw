#! python3
# openSocial.pyw - open the regular sites I use personally on my laptop.

import webbrowser, sys

sites = {  'gemini': 'https://gemini.google.com/app'
         , 'youtube': 'https://www.youtube.com/'
         , 'atbswp': 'file:///C:/Users/ooh7a/Desktop/bookLibrary/automatetheboringstuffwithpython_new.pdf'
         , 'google': 'https://www.google.com/search' }

new_address = ''
if len(sys.argv) > 1:
    addresses = sys.argv[1:]
    for address in addresses:
        address = address.lower().strip()
        if address in sites:
            webbrowser.open(sites[address])
        else:
            new_address = f"https://www.{address}.com"
            webbrowser.open(new_address)
else:
    for address in sites:
        webbrowser.open(sites[address])