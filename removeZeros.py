#! python3
# removeZeros.py - To remove the zeros from files such as spam0042.txt

import re, os 

# TODO: Get the regex
pattern = re.compile(r"""^([a-zA-Z_-]+)         # before
                     (0+)        # zeros
                     (\d.*)$             # after
                     """, re.VERBOSE)

# TODO: Use a for loop to go through all the files in the current directory
for filename in os.listdir('.'):
    mo = pattern.search(filename)

    # TODO: Check if the file has zeros
    if mo is None:
        continue

    # TODO: Seperate the sections of the regex on different variables
    before = mo.group(1)
    zeros = mo.group(2)
    after = mo.group(3)

    # TODO: Format the new filename and save in a variable
    without_zeros = f"{before}{after}"

    # TODO: Get the abs path
    abs_cwd = os.path.join('.')
    abs_filename = os.path.join(abs_cwd, filename)
    abs_without_zeros = os.path.join(abs_cwd, without_zeros)

    # TODO: Rename the files (comment until we check)
    print(f"renaming{abs_filename} to {abs_without_zeros}")
    # os.rename(abs_filename, abs_without_zeros)