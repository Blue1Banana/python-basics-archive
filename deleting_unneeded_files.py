#! python3
# deleting_unneeded_files.py - Delets the most massive directory or file or unneeded files in a directory.

import send2trash, os

directory_inventory = {}
file_inventory = {}
greatest_dir = {}
greatest_file = {}

# TODO: Define a function that walks through a directory tree and gets the size of the files and folder
def getSize(directory):
    # TODO: Get the absolute path of directory
    abs_dir = os.path.abspath(directory)
    # TODO: Check if directory exists
    if not os.path.exists(abs_dir):
        return f"{directory} not found."
    # TODO: Walk through directory tree
    for foldername, subfolders, filenames in os.walk(abs_dir):
        folder_size_byte = 0
        file_size_byte = 0
        for filename in filenames:
            file_path = os.path.join(foldername, filename)
            if file_path == abs_dir:
                continue
            try:
                file_size_byte = os.path.getsize(file_path)
                folder_size_byte += file_size_byte
            except OSError:
                continue
            file_size_mb = round(file_size_byte / (1024 * 1024), 2)
            folder_size_mb = round(folder_size_byte / (1024 * 1024), 2)
            file_inventory[file_path] = file_size_mb
        directory_inventory[foldername] = folder_size_mb
    return " Scanning finished. ".center(100, '=')



# TODO: Define a function that checks the largest size in an inventory and deletes it
def greatestSize():
    max_dir = ""
    max_file = ""
    max_dir_size = -1
    max_file_size = -1

    
    for path, size in directory_inventory.items():
        if size > max_dir_size:
            max_dir_size = size
            max_dir = path
    greatest_dir[max_dir] = max_dir_size
                    

    for path, size in file_inventory.items():
        if size > max_file_size:
            max_file_size = size
            max_file = path
    greatest_file[max_file] = max_file_size
    
    return f"Biggest directory: {greatest_dir}.\n Biggest file: {greatest_file}."



# TODO: Define a function that deletes the biggest file or folder
def freeSpace(pick):
    path_dir = list(greatest_dir)[0]
    path_file = list(greatest_dir)[0]
    if pick == 1:
        print(f" deleting {os.path.basename(path_file)}... ".center(100, '='))
        # send2trash.send2trash(path_file)
        return f"{os.path.basename(path_file)} has been successfully deleted."
    elif pick == 2:
        if path_dir == os.getcwd() or path_dir == os.path.abspath('.'):
            return f"Warning!: cannot delete the current working directory."
        print(f" deleting {os.path.basename(path_dir)}... ".center(100, '='))
        # send2trash.send2trash(path_dir)
        return f"{os.path.basename(path_dir)} has been successfully deleted."
    


# TODO: Define a UI function
def userInterface():
    # TODO: Get the user input for the getsize function
    print(" DELETE UNNECESARILY LARGE FOLDERS OR FILES ".center(100, '='))
    u_dir = input("Type the directory you want to scan (defaulting to cwd): ")
    if not u_dir:
        u_dir = '.'
    print(getSize(u_dir))
    print(" Scanning for the biggest directory and file... ".center(100, '='))
    print(greatestSize())
    u_choice = input("Do you want to delete any of them?(y/n): ")
    u_choice = u_choice.lower().strip()
    if u_choice == 'y':
        print("Choose which one you want to delete:\n1. The file.\n2. The directory.")
        u_pick = input("Pick a number: ").strip()
        if u_pick:
            print(freeSpace(int(u_pick)))
        else:
            print("Error: pick were unclear.")
    return " Session ended. ".center(100, '=')
    
print(userInterface())