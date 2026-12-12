#! python3
# openLink.pyw - Open all links on a page in separate browser tabs.

import webbrowser, sys

if len(sys.argv) > 1:
    links = sys.argv[1:]
    for link in links:
        webbrowser.open(link)