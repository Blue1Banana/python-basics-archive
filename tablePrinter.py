#! Python3
# tablePrinter.py - Print a list of lists as a table

tableData = [['apples', 'oranges', 'cherries', 'banana'],
             ['Alice', 'Bob', 'Carol', 'David'],
             ['dogs', 'cats', 'moose', 'goose']]

longestString = ''
for row in range(len(tableData)):
    for col in range(4):
        if len(longestString) < len(tableData[row][col]):
            longestString = tableData[row][col]
        else:
            continue

def printTable(table):
    for item in range(4):
        for package in range(len(tableData)):
            print(str(tableData[package][item].rjust(len(longestString))), end='')
        print()
    return ''

print(printTable(tableData))
