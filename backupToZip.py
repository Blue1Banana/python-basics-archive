#! python3
# backupToZip.py - Copies an entire folder and its contents into
# a ZIP file whose filename increments.

import zipfile, os 



# TODO: Backup the entire contents of "folder" into a ZIP file.
def backupToZip(folder):
    folder = os.path.abspath(folder)

    # TODO: Figure out the filename this code should use based on what files already exist.
    number = 1
    while True:
        zip_filename = f"{os.path.basename(folder)}_{number}.zip"
        if not os.path.exists(zip_filename):
            break
        number += 1

    # TODO: Create the ZIP file.
    print(f"Creating {zip_filename}...")
    backup_zip = zipfile.ZipFile(zip_filename, 'w')

    # TODO: Walk the entire folder tree and compress the files in each folder.
    for foldername, subfolders, filenames in os.walk(folder):
        print(f"Adding files in {foldername}...")
        # TODO: Add the current folder to the ZIP file.
        backup_zip.write(foldername)
        # TODO: Add all the files in this folder to the ZIP file.
        for filename in filenames:
            newBase = f"{os.path.basename(folder)}_"
            if filename.startswith(newBase) and filename.endswith('.zip'):
                # TODO: Don't backup the backup ZIP files.
                continue
            backup_zip.write(os.path.join(foldername, filename))
    backup_zip.close()
    print('Done.')



backupToZip('C:\\delicious')