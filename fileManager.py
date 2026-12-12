#! python3
# fileManager - Create test files, backup to a zipfile or display files.

import os, zipfile, logging, traceback

logging.basicConfig(filename='fileManager.txt', level=logging.ERROR, format='%(asctime)s -  %(levelname)s -  %(message)s')



# TODO: Define test file generator
def generateTestFiles(folder, num, extension='.txt'):
    # TODO: Get the absolute path and basename for the folder
    folder_abs = os.path.abspath(folder)
    folder_basename = os.path.basename(folder_abs)
    
    # TODO: Check if the folder exists (if it does, print out a notice, if doesn't, create that folder.)
    if os.path.exists(folder_abs):
        print(f"Folder already exists. Generating files inside {folder_basename}")
    else:
        os.makedirs(folder_abs, exist_ok=True)

    # TODO: Clean the extension (make sure that it starts with a dot.)
    extension = f".{extension}".strip() if not extension.startswith('.') else extension.strip()

    # TODO: Clean the n (number) and turn it into an integer.
    num = int(num)
    total_files = 0

    # TODO: Use a for loop to create the files (make sure the filename doesn't exist in the folder first.)
    header = f"Adding {num} files to {folder_basename}..."
    for f in range(1, num + 1):
        filename = f"test_file_{f}{extension}"
        filepath = os.path.join(folder_abs, filename)

        with open(filepath, 'w') as file:
            file.write(f"This is the test file number: {f}")
        total_files += 1

    # TODO: See if the user wants to display the files in the folder or no (if yes, call fileDisplayer() function.)
    choice = input(f"\nDo you want to view the files in {folder_basename}? (y/n): ").lower().strip()
    if choice == 'y':
        print(displayFiles(folder_basename, extension))

    # TODO: Return a message with the amount of files generated into foldername
    return f"Total of ({total_files}) files of type ({extension}) were add to ({folder_basename})."


# TODO: Define file displayer
def displayFiles(folder, extension=''):
    # TODO: Get the absolute path of the folder
    folder_abs = os.path.abspath(folder)
    folder_basename = os.path.basename(folder_abs)

    # TODO: Check if the folder is available (If not return a notice.)
    if not os.path.exists(folder_abs):
        logging.error('This function wouldn\'t work, because the folder doesn\'t exist.')
        return f"Error: ({folder}) were not found."

    # TODO: Clean the extension (if it doesn't start with a dot then add it)
    extension = extension.strip().lower()
    if extension and not extension.startswith('.'):
        extension = f".{extension}"

    # TODO: Save the files in a variable
    files = os.listdir(folder_abs)
    if not files:
        logging.error("This function wouldn't work because the folder is empty.")
        return f"({folder}) is empty."
    total_count = 0
    header = f" Displaying files in {folder_basename} "
    print(header.center(50, '.'))
    # TODO: Use a for loop to go through the files and print them (if an extension is provided specify the display.)
    for f in files:
        file_path = os.path.join(folder_abs, f)
        if os.path.isfile(file_path):
            if not extension or f.lower().endswith(extension):
                print(f" -> {f}")
                total_count += 1

    # TODO: Return a message with the total of files displayed.
    footer = f"Total files displayed: {total_count}"
    return footer.ljust(50, '.')






# TODO: Def a backup to zip function
def backupFilesTozip(folder, extension='', exception=False):
    # TODO: Get the folder's absolute path and the basename
    abs_folder = os.path.abspath(folder)
    basename_folder = os.path.basename(folder)
    extension = extension.strip().lower()
    if extension and not extension.startswith('.'):
        extension = f".{extension}"

    # TODO: Check if the folder exists or not
    if not os.path.exists(abs_folder):
        os.makedirs(abs_folder, exist_ok=True)

    # TODO: Generate zip filenames
    count = 1
    while True:
        zip_filename = f"{basename_folder}_{count}.zip"
        if not os.path.exists(zip_filename):
            break
        count += 1
    
    # TODO: Create the backup zip file
    print(f" Creating {basename_folder} ".center(50, '.'))
    with zipfile.ZipFile(zip_filename, 'w') as backup_zip:
        total_files = 0

        # TODO: Walk through the files and subfolders in folder
        for foldername, subfolders, filenames in os.walk(abs_folder):
            print(f" Adding files in {foldername} ".center(50, '.'))
            rel_path = os.path.relpath(foldername, os.path.dirname(abs_folder))
            backup_zip.write(foldername, arcname = rel_path)
            for file in filenames:
                if file == zip_filename and file.endswith('.zip'):
                    continue
                is_match  = file.lower().endswith(extension) if extension else False
                if not extension:
                    should_add = True 
                elif exception:
                    should_add = not is_match
                else:
                    should_add = is_match
                if should_add:
                    path_file = os.path.join(foldername, file)
                    arcname = os.path.relpath(path_file, os.path.dirname(abs_folder))
                    backup_zip.write(path_file, arcname = arcname)
                    total_files += 1

    
    footer = f"Done! {total_files} files were added to {foldername}"
    return footer.center(50, '.')





# TODO: Def a function that gets the folder with the greatest desk space in a directory tree
def getSpeceCulprit(folder=''):
    # TODO: Get the absolute path of folder
    abs_folder = os.path.abspath(folder)
    basename_folder = os.path.basename(folder)

    # TODO: Check if abs_folder exists (if not return folder name doesn't exist)
    if not os.path.exists(abs_folder):
        logging.error("The function wouldn't work because the folder doesn't exist.")
        return f"{folder} doesn't exist."
    
    # We'll store the folder name and it's size in this dictionary
    folder_inventory = {}

    # TODO: Use os.walk to go through folder
    print(f" Scanning {basename_folder}... ".center(50, '='))

    # get the total size inside each foldername
    for foldername, subfolders, filenames in os.walk(abs_folder):
        total_folder_size = 0

        for filename in filenames:
            path_filename = os.path.join(foldername, filename)
            try:
                total_folder_size += os.path.getsize(path_filename)
            except OSError:
                continue
        
        folder_inventory[foldername] = total_folder_size

    biggest_folder = ""
    max_size = -1
    
    for path, size in folder_inventory.items():
        if max_size < size:
            max_size = size
            biggest_folder = path

    size_mb = round(max_size/(1024 * 1024), 2)
    
    return f"{biggest_folder} is the culprit inside {basename_folder} with {size_mb}MBs!"





# TODO: Format the main program
def userInterface():
    print(" File Manager ".center(50, '.'))
    print("1. Generate test files.\n2. Display files.\n3. Backup files to zip file.\n4. Find the folder with the biggist size in a directory (the space culprit).")
    # TODO: Get user's input
    choice = int(input('Choice: '))
    if choice == 1:
        u_folder = input("Folder name: ")
        u_ext = input("File extension (e.g. txt or py)[optional]: ")
        u_input = input("Number of files to generate: ")
        if u_input.isdigit():
            u_num = int(u_input)
        else:
            print("Invalid number. Defaulting to 1.")
            u_num = 1
        print(generateTestFiles(u_folder, u_num, u_ext))
    elif choice == 2:
        u_folder = input("Folder name: ")
        u_ext = input("File extension (e.g. txt or py)[optional]: ")
        print(displayFiles(u_folder, u_ext))
    elif choice == 3:
        u_folder = input("Folder name: ")
        u_except = input("Do you want to except an extension out?(y/n)[if y specify the extension it down] ").strip().lower()
        u_ext = input("File extension (e.g. txt or py)[optional]: ")
        u_exception = False
        if u_except == 'y':
            u_exception = True
        print(backupFilesTozip(u_folder, u_ext, u_exception))
    elif choice == 4:
        u_folder = input("Folder name: ")
        print(getSpeceCulprit(u_folder))
    return 'Done!'

print(userInterface())