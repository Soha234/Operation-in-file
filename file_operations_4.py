#Program to copy odd lines of one file to another
#Open file in read mode
fn = open('demo.txt', 'r')

#Open other file in write mode
fn1 = open('updated2.txt', 'w')

#Read the content of the file line by line
cont = fn.readlines()
type(cont)
for i in range (1, len(cont) + 1):
    if(i % 2 != 0):
        fn1.write(cont[i-1])
    else:
        pass

#Close the file
fn1.close()

#Open file in read mode
fn1 = open('updated.txt', 'r')
#Read the content of the file
cont1 = fn1.read()
#Pring the content of the file
print(cont1)
#Close all files
fn.close()
fn1.close()