import traceback

try:
    raise Exception('Hello from exception.')
except:
    with open("error_info.txt", "w") as error_file:
        error_file.write(traceback.format_exc())