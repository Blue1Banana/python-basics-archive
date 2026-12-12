#! python3
# renameDates.py - Rename filenames from American MM-DD-YYYY to European DD-MM-YYYY.

import shutil, os, re 

# TODO: Create regex to match American date format.
date_pattern = re.compile(r"""^.*?          # Matches all text before the date
                          ((0|1)?\d)        # matches one or more digits for the month
                          ((0|1|2|3)?\d)    # Matches one or two digits for the day
                          ((19|20)?\d\d)    # Matches four digits for the year
                          .*?$              # All the text after the date
                          """, re.VERBOSE)

# TODO: Loop over the files in the current working directory.
for filename in os.listdir('.'):
    mo = date_pattern.search(filename)

    # TODO: Skip files without dates
    if mo == None:
        continue 

    # TODO: Get the different parts of the filename
    before_part = mo.group(1)
    month_part = mo.group(2)
    day_part = mo.group(4)
    year_part = mo.group(6)
    after_part = mo.group(8)
    
    # TODO: Form the European date format filename.
    euro_filename = f"{before_part}{day_part}-{month_part}-{year_part}{after_part}"
    
    # TODO: Get the full absolute file paths.
    abs_working_dir = os.path.join('.')
    amer_filename = os.path.join(abs_working_dir, amer_filename)
    euro_filename = os.path.join(abs_working_dir, euro_filename)
    
    # TODO: Rename the files.
    print('Renaming "%s" to "%s"...' % (amer_filename, euro_filename))
    #shutil.move(amer_filename, euro_filename)      # uncomment after testing