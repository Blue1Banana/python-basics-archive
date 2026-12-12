#! python3
# euroDateToAmerDate.py - Changes filenames from European date format to American date format.

import os, re 

pattern = re.compile(r"""^(.*?)             # Gets everything before the date
                     ((?:0|1|2|3)?\d)       # one or two digits of the day date
                     [-./\s]?             # optional seperator
                     ((?:0|1)?\d)           # one or two digits of the month date
                     [-./\s]?             # optional seperator
                     ((?:19|20)\d\d)        # for digits of the year
                     (.*?)$                  # Gets everything after the date
                     """, re.VERBOSE)


# TODO: Loop through the filenames in the cwd
for filename in os.listdir('.'):
    mo = pattern.search(filename)

    # TODO: Only get the files that has the mo 
    if mo is None:
        continue 


    # TODO: Store each part of the date in a variable each
    before = mo.group(1)
    day = mo.group(2)
    month = mo.group(3)
    year = mo.group(4)
    after = mo.group(5)


    # TODO: Format the filename with the American date format
    american_date_filename = f"{before}{month}-{day}-{year}{after}" 


    # TODO: Get the abs path
    abs_cwd = os.path.join('.')
    abs_european = os.path.join(abs_cwd, filename)
    abs_american = os.path.join(abs_cwd, american_date_filename)


    # TODO: Rename the files 
    os.rename(abs_european, abs_american)


    # TODO: Print the renamed filenames 
    print(american_date_filename)