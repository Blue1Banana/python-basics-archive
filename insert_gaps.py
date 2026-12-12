#! python3
# insert_gaps.py - Insert gaps between ordered files so that a new file can be saved

import os, shutil, re

def insertGaps(directory, prefix, gap_spot):
    abs_directory = os.path.abspath(directory)
    if not os.path.exists(abs_directory):
        return "Error: directory not found."
    if not prefix:
        return "Error: prefix is empty."
    prefix_escaped = re.escape(prefix)
    if not gap_spot:
        return "Error: gap spot is empty."
    gap_spot = int(gap_spot)
    
    # TODO: Get the pattern of the filename
    pattern = re.compile(f"^({prefix_escaped})(\d+)(.*)$", re.IGNORECASE)

    # TODO: Go through the files in directory and extract the ones the match the pattern and save them in a list
    files = [f for f in os.listdir(abs_directory) if pattern.search(f)]
    files.sort(reverse=True)

    # TODO: Go through the list and extract the parts of the filename
    for filename in files:
        match = pattern.search(filename)
        match_prefix = match[1]
        match_number = match[2]
        match_extension = match[3]

        original_number = int(match_number)
        if gap_spot <= original_number:
            original_number += 1
            new_filename = f"{match_prefix}{str(original_number).zfill(len(match_number))}{match_extension}"
            shutil.move(os.path.join(abs_directory, filename), os.path.join(abs_directory, new_filename))
            print(f" Renaming {filename} to {new_filename}... ".center(100, '*'))

    return "Inserting gaps is done.".center(100, '*')
    


def userInterface():
    print(f" CREATING GAPS BETWEEN NUMBERED FILES... ".center(100, '*'))
    u_dir = input("Specify a directory: ")
    u_prefix = input("Specify a prefix: ")
    u_gap = input("At what number should the gap be inserted? ")
    if u_dir and u_prefix and u_gap:
        print(insertGaps(u_dir, u_prefix, u_gap))
    else:
        return "Error: please specify a directory, prefix and a gap number."
    
    return 'Concluded.'


print(userInterface())