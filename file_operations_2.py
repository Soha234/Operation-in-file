#Read first line of file
file = open('demo.txt', 'r')
print("Reading the first line...")
print(file.readline())
file.close()

#Reading first three lines of file
file = open('demo.txt', 'r')
print("Reading multiple lines...")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

#Looping through all the lines of the file
file = open('demo.txt', 'r')
print("Looping through the lines...")
for line in file:
    print(line)
file.close()

#Read all lines of file
file = open('demo.txt', 'r')
print("Reading all the lines...")
print(file.readlines())
file.close()