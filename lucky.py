#! python3
# lucky.py - Opens several google search results.

import requests, sys, webbrowser, bs4

import logging

from urllib.parse import unquote

logging.basicConfig(
    filename = 'lucky.txt',
    level = logging.DEBUG,
    format ='%(asctime)s - %(levelname)s - %(message)s',
    datefmt = '%Y-%m-%d %I:%M:%S %p'
)

logging.debug('Logging lucky.pyw...')

# Check if the user actually passed a search term
if len(sys.argv) >= 2:
    search_terms = '+'.join(sys.argv[1:])
else:
    search_terms = input('Enter your search terms: ')

if not search_terms.strip():
    print('Usage: lucky.py [search terms]')
    logging.warning('Program exited: no search term provided')
    sys.exit()

# Target the 'lite' URL structure instead of 'html'
url = 'https://lite.duckduckgo.com/lite/'
payload = {'q': search_terms}
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}


# TODO: Display a text while downloading the google page
print('Searching...')

# TODO: Download the google page
res = requests.post(url, data=payload, headers=headers)

# TODO: Check if the page was downloaded
res.raise_for_status()

# Save the true html in a file
with open('duckduckgo_page.html', 'w', encoding = 'utf-8') as f:
    f.write(res.text)
# TODO: Retrieve top search result links
soup = bs4.BeautifulSoup(res.text, 'html.parser')

# Get all the a elements
link_elems = soup.select('a.result-link')


# Target links containing Google's clean fallback URL parameter


# TODO: Remove any duplicates in the list
link_elems = list(dict.fromkeys(link_elems))
logging.debug(f"Total link elements matched: {len(link_elems)}")



# Open up to 5 tabs
num_open = min(5, len(link_elems))
print(f"Openning {num_open} search results...")

url_to_open = ''
for i in range(num_open):
    raw_url = link_elems[i].get('href')
    # Check if it's a DuckDuckGo redirect link containing 'uddg='
    if 'uddg=' in raw_url:
        # Split the string at 'uddg=' and take everything after it
        encoded_url = raw_url.split('uddg=')[1]
        # Clean up any remaining URL arguments if they exist
        encoded_url = encoded_url.split('&')[0]
        # Decode the URL characters (like transforming %3A%2F%2F back into ://)
        url_to_open = unquote(encoded_url)
    else:
        url_to_open = raw_url
    print(f"Opening {url_to_open}")
    webbrowser.open(url_to_open)



input("\nPress Enter to finish...")
logging.debug('End of program.')