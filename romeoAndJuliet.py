#! python
# romeoAndJuliet.py - download the entire play book for romeo and juliet from a
# specific book site.

import requests

# TODO: Get the web page
res = requests.get('https://automatetheboringstuff.com/files/rj.txt')

# TODO: Make sure that the page exists
try:
    res.raise_for_status()
    # TODO: Open a text file
    with open('RomeoAndJuliet.txt', 'wb') as play_file:
        # TODO: Iterate through the chuncks of characters in the web page and write the to the text file
        for chunck in res.iter_content(100000):
            play_file.write(chunck)
except Exception as e:
    print(f"Error: {e}")