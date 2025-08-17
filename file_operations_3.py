#Program to remove lines starting with any prefix
file1 = open('demo.txt', 'r')
file2 = open('updated.txt', 'w')
#Writing mode can create a new file if it doesn't exist

#Reading each line from original text file
for line in file1.readlines():
    #Reading all lines that do not
    if not (line.startswith('What')):

        #printing those lines
        print(line)
        #storing only those lines that do not begin with "What"
        file2.write(line)

#Close and save the files
file1.close()
file2.close()