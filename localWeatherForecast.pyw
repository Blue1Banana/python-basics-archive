#! python3
# localWeatherForecast.pyw - Open the browser to the URL for my local weather.

import webbrowser, sys

if len(sys.argv) == 2:
    # get the city specified on the command line
    city = sys.argv[1]
    webbrowser.open(f"https://www.google.com/search?q={city}+weather")
elif len(sys.argv) > 2:
    # get the multiple command line arguments
    cities = sys.argv[1:]
    for city in cities:
        webbrowser.open(f"https://www.google.com/search?q={city}+weather")
else:
    # default to my local forecast
    webbrowser.open('https://www.google.com/search?q=ajman+weather')