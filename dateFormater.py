#! python3
# dateFormater.py - turn dates from clipboard into one format

# TODO: import re and pyperclip
import pyperclip, re

# TODO: catch the dates in different formats
dateRegex = re.compile(r'''(
    (\d{1,4})               # day or month or year - start
    ([\s|-|/|.]?)           # optional seperator
    (\d{1,2})               # day or month - middle
    ([\s|-|/|.]?)           # optional seperator
    (\d{1,4})               # day or month or year - end
    )''', re.VERBOSE)

# TODO: get the text from clipboard

raw_text = str(pyperclip.paste())
text = re.sub(r'[\n\r]+', '', raw_text)
dates = []

# TODO: get the dates from text and append it to a list

for date in dateRegex.findall(text):
    start = date[1]
    middle = date[3]
    end = date[5]

    if len(start) == 4:
        year = start
        a, b = int(middle), int(end)
        if a > 12:
            day, month = middle, end
        elif b > 12:
            day, month = end, middle
        else:
            day, month = end, middle
        edited_date = f"{day.zfill(2)}-{month.zfill(2)}-{year}"
    elif len(end) == 4:
        year = end
        a, b = int(start), int(middle)
        if a > 12:
            day, month = start, middle
        elif b > 12:
            day, month = middle, start
        else:
            day, month = start, middle
        edited_date = f"{day.zfill(2)}-{month.zfill(2)}-{year}"
    else:
        pass
    dates.append(edited_date)


# TODO: return the modified dates to the clipboard with a message

if len(dates) > 0:
    pyperclip.copy('\n'.join(dates))
    print('Copied to clipboard: ')
    print('\n'.join(dates))
else:
    print('No dates were found.')
