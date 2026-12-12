import bs4, requests

# Get the response (download) from server
res = requests.get('http://nostarch.com')

# Check for the status
res.raise_for_status()

# Create a res BeautifulSoup object.
no_starch_soup = bs4.BeautifulSoup(res.text)

# Get the type of no_starch_soup
type(no_starch_soup)


# TODO: open example_file and turn it into a BeautifulSoup object
with open('example.html') as example_file:
    example_file_soup = bs4.BeautifulSoup(example_file)
# TODO: Check example_file_soup type
type(example_file_soup)


# TODO: We get the element tag with an id of author from example_file_soup
elem = example_file_soup.select('#author')

# TODO: We check for elem type
type(elem)

# TODO: We check elem length
len(elem)

# TODO: We get elem text
elem[0].get_text()

# TODO: We get the whole elem tags and html text
str(elem)

# TODO: We get all elem attributes and their value
elem[0].attrs

# TODO: Get the p elements in the html file
p_elem = example_file_soup.select('p')
# TODO: Check the type of p_elem
type(p_elem)
# TODO: Get the length of p_elem
len(p_elem)
# TODO: Get the text and html tags from the 3 p elements available
p_elem[0].get_text()
str(p_elem[0])
p_elem[1].get_text()
str(p_elem[1])
p_elem[2].get_text()
str(p_elem[2])

# TODO: Get the first span element in example_file_soup
span_elem = example_file_soup.select('span')[0]

# TODO: Display the span_elem
str(span_elem)

# TODO: Get the value of the id attribute in the span_elem
span_elem.get('id')

# TODO: Check a non existent attribute value in span_elem and check if it equals None
span_elem.get('gibberish') == None
# TODO: Get span_elem attributes
span_elem.attrs