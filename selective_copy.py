#! python3
# selective_copy.py - Walk a directory and copy files that has a certain extnesion into a new folder.

import os, shutil

# TODO: Define a function that takes three parameters, folder, extension and new folder
def selectiveCopy(extension, new_directory, directory):
    # TODO: Get the absolute path for dirctory and new_directory
    abs_directory = os.path.abspath(directory)
    abs_new_directory = os.path.abspath(new_directory)

    # TODO: Ensure that extension starts with a dot (.) and is stripped of extra spaces
    extension = f".{extension}".strip() if not extension.startswith('.') else extension.strip()

    # TODO: Check if directory exists, if not return a message
    if not os.path.exists(abs_directory):
        return f"Directory not found ({directory})."

    # TODO: Check if new_directory exists, if not then make it
    if not os.path.exists(abs_new_directory):
        os.makedirs(abs_new_directory, exist_ok=True)

    # TODO: Walk through directory
    print(f" Scanning {os.path.basename(abs_directory)}... ".center(50, '-'))
    total_match = 0
    for foldername, subfolders, filenames in os.walk(abs_directory):
        if foldername == abs_new_directory:
            continue
        for filename in filenames:
            file_path = os.path.join(foldername, filename)
            if filename.lower().endswith(extension):
                shutil.copy(file_path, abs_new_directory)
                total_match += 1
    
    if not total_match:
        print(f"No filenames with {extension} extension were found in {os.path.basename(abs_directory)}")

    return 'Done.'










def userInterface():
    print(" Selective Copy ".center(50, '-'))
    u_dir = input("Select a folder to copy files from [default cwd]: ").lower()
    u_ext = input("Select an the file type: ").lower()
    u_new = input("The new folder you want to copy in: ").lower()
    if not u_dir.strip():
        u_dir = os.getcwd()
    print(selectiveCopy(u_ext, u_new, u_dir))
    return 'Finished.'





print(userInterface())