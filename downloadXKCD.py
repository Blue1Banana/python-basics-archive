#! python 3
# downloadXKCD.py - Download all XKCD comics from their webpage


import requests, os, bs4, logging
logging.basicConfig(filename= 'xkcd_log.txt', level=logging.DEBUG,
                    format='%(asctime)s, %(levelname)s, %(message)s, %(filename)s, %(lineno)d, %(funcName)s',
                    datefmt="%Y/%m/%d %H:%M:%S")

logging.debug("Starting (downloadXKCD.py)...")

logging.warning(f"Configuring proxies...")
custom_proxies = {
    'http': 'http://192.168.49.1:8181',
    'https': 'http://192.168.49.1:8181'
}

# Starting url
url = 'https://xkcd.com/'

logging.info('Creating a directory to save the comic images.')
# Make a directory to store the comics
os.makedirs('xkcd', exist_ok=True)

logging.debug(f"A loop to go through the comic images in {url} and download each one of them.")
# Make sure we're not at the most beginning
while not url.endswith('#'):
    logging.info(f"Downloading {url}...")
    # TODO: Download the webpage
    print(f"Downloading page {url}...")
    res = requests.get(url, proxies=custom_proxies)
    logging.warning(f"Potential Error if {url} coundn't be accessed...")
    res.raise_for_status()

    soup = bs4.BeautifulSoup(res.text)

    # TODO: Find the url of the comic image
    comic_element = soup.select('#comic img')

    # TODO: Download the image
    if comic_element == []:
        logging.warning(f"Iteration skipped since no image was found.")
        print('Could not find comic image.')
    else:
        comic_url = 'https:' + comic_element[0].get('src')
        print(f"Downloading {comic_url}...")
        res = requests.get(comic_url, proxies=custom_proxies)
        logging.warning(f"Potential Error if {comic_url} couldn't be accessed...")
        res.raise_for_status()

    # TODO: Save the image to ./xkcd
    logging.info(f"Saving the comic image...")
    with open(os.path.join('xkcd', os.path.basename(comic_url)), 'wb') as image_file:
        for chunk in res.iter_content(100000):
            image_file.write(chunk)

    # TODO: Get the previous button url
    logging.info(f"Going to the previous page...")
    prev_link = soup.select('a[rel="prev"]')
    url = 'https://xkcd.com/' + prev_link[0].get('href')

print('Done.')