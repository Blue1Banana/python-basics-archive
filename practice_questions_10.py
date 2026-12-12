# 1 - Write an assert statement that triggers an AssertionError if the variable spam is an integer less than 10.
# spam = 12
# spam = 6
# assert spam >= 10, "spam must be at least 10 or more."
# 2 - Write an assert statement that triggers an AssertionError if the variables eggs and bacon contain strings that are the same as 
# each other, even if their cases are different (that is, 'hello' and 'hello' are considered the same, and 'goodbye' and 'GOODbye' 
# are also considered the same)
# eggs = 'raw '.lower().strip()
# bacon = '   RAW'.lower().strip()

# assert eggs != bacon, "eggs and bacon must have different strings."
# 3 - Write an assert statement that always triggers an AssertionError.
# assert False, "Infinite AssertionError."
# 4 - What are the two lines that your program must have in order to be able to call logging.debug()?
# import logging
# logging.basicConfig(level = logging.DEBUG, format = "%(asctime)s - %(levelname)s - %(message)s")
# 5 - What are the two lines that your program must have in order to have logging.debug() send a logging message to a file named 
# programLog.txt?
# import logging
# logging.basicConfig(filename = "programLog.txt",level = logging.DEBUG, format = "%(asctime)s - %(levelname)s - %(message)s")
# 6 - What are the five logging levels?
# form high to low:
# logging.CRITICAL
# logging.ERROR
# logging.WARNING
# logging.INFO
# logging.DEBUG
# 7 - What line of code can you add to disable all logging messages in your program?
# logging.disable(logging.CRITICAL)
# 8 - Why is using logging messages better than using print() to display the same message?
# Because logging allow us to specify the importance of the message we're logging, and we can disable all of the logging messages
# with one call unlike print() that we might delete important print() calls accidentally.
# 9 - What are the differences between the Step, Over, and Out buttons in the Debug Control window?
# Step in let us step into a function line by line while step over let us skip going into functions while step out let us escape 
# from a function we're already inside.
# 10 - After you click Go in the Debug Control window, when will the debugger stop?
# At the first breakpoint.
# 11 - What is a breakpoint?
# A chosen line where we want our program to pause.
# 12 - How do you set a breakpoint on a line of code in VS Code?
# By pressing the red dot on the left of the row number




