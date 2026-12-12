#! python3
# file_gaps_filler.py - Find files with certain prefix and locate any gaps in numbering.

import os, shutil, re

# TODO: Define a function with a directory and a prefix 
def fillGaps(directory, prefix):

    # TODO: Get the absolute path for directory
    dir_abs = os.path.abspath(directory)

    # TODO: Check if the directory exists
    if not os.path.exists(dir_abs):
        return f"Error: directory [{directory}] not found!"
    
    # TODO: Check if the prefix is specified
    if not prefix:
        return "Error: prefix were not specified."
    prefix = prefix.lower().strip()

    # TODO: Create a regex for the pattern 
    prefix_escaped = re.escape(prefix)
    pattern = re.compile(f"^({prefix_escaped})(\d+)(.*)$", re.IGNORECASE)

    # TODO: Create a list and save all the files that starts with the prefix
    files = [f for f in os.listdir(dir_abs) if pattern.search(f)]
    files.sort()

    # TODO: Extract the groups of info from each file
    for index, filename in enumerate(files):
        match = pattern.search(filename)
        match_prefix = match[1]
        match_number = match[2]
        match_extension = match[3]

        # TODO: Create an expected number as a start that increments with each iteration
        expected_number = index + 1

        # TODO: Format the number to match the original padding
        new_number = str(expected_number).zfill(len(match_number))

        # TODO: create a new filename
        new_filename = f"{match_prefix}{new_number}{match_extension}"

        # TODO: Check if the filnames in the folder match the new filename if not rename it.
        if filename != new_filename:
            # shutil.move(os.path.join(dir_abs, filename), os.path.join(dir_abs, new_filename))
            print(f" Renaming {filename} to {new_filename}... ".center(100, '*'))

    return 'Done!'



def userInterface():
    print(f" FILLING NUMBERING GAPS BETWEEN FILES... ".center(100, '*'))
    u_dir = input("Specify a directory: ")
    u_prefix = input("Specify a prefix: ")
    if u_dir and u_prefix:
        print(fillGaps(u_dir, u_prefix))
    else:
        return "Error: please specify a directory and a prefix."
    
    return 'Concluded.'


print(userInterface())