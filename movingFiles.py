#!python3
# movingFiles.py - moving files from one directory to another

import os

source_dir = os.path.join('capitals_quiz')
quizes_dist_dir = 'C:\\PythonProjects\\capitals_quiz\\quizes'
answers_dist_path = 'C:\\PythonProjects\\capitals_quiz\\answers'

quizes_basename = 'capitalsquiz'
answers_basename = 'capitalsquiz_answers'
try:
    # TODO: go through the files on the source directory
    for filename in os.listdir(source_dir):
        # TODO: catch the desired files and save it in it's according directory
        if filename.startswith(answers_basename) and filename.endswith('txt'):
            old_path = os.path.join(source_dir, filename)
            new_path = os.path.join(answers_dist_path, filename)
            if not os.path.exists(new_path):
                os.rename(old_path, new_path)
                print(f"Succefully transferred: {filename}")
            else:
                print(f"{filename} already in file!")
        elif filename.startswith(quizes_basename) and filename.endswith('txt'):
            old_path = os.path.join(source_dir, filename)
            new_path = os.path.join(quizes_dist_dir, filename)
            if not os.path.exists(new_path):
                os.rename(old_path, new_path)
                print(f"Successfully transferred: {filename}")
            else:
                print(f"{filename} already in file!")

except Exception as e:
    print(f"Operation failed! {e}")
