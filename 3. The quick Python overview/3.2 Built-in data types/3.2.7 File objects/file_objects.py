import os # The os module provides functions for working with files and paths.

file = open("file_objects", "w") # The open statement creates a file object, in write ("w") mode.

file.write("First line with necessary newline character\n")
file.write("Second line to write to the file\n")
file.close()

file = open("file_objects", "r") # Opens the same file again, this time in read ("r") mode.
first_line = file.readline()
second_line = file.readline()
file.close()

print(first_line, second_line)

directory = os.getcwd()
print(directory) # The directory shown will depend on your environment.

filename = os.path.join(directory, "file_objects") # The join() method combines the directory and filenames into an absolute pathname.
print(filename) # /home/joel/Área de Trabalho/Programming Projects/Python/file_objects

file = open(filename, "r")
print(file.readline())
file.close()


