#Open file and read its contents
file = open('demo.txt', 'r')
print(file.read())
file.close()

#Open file and read its beginning 8 characters
file = open('demo.txt', 'r')
print("\n Read the characters individually \n")
print(file.read(8))
file.close()

file = open('demo.txt', 'a')
file.write("Python is one of the most in-demand skills (LinkedIN, Indeed).")
file.write("Python powers chatGPT, Tensorflow, PyTorch, and sci-kit-learn-key tools in AI.")
file.close()
