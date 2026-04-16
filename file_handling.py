filename = "sample.txt"

with open(filename, "w") as f:      # open() with "w" mode creates/overwrites the file
    f.write("Hello, World!\n")
    f.write("Python file handling is easy.\n")

print("File written successfully.")

with open(filename, "r") as f:      # open() with "r" mode reads the file
    content = f.read()              # read() loads entire file content as a string

print("File contents:")
print(content)

with open(filename, "a") as f:      # open() with "a" mode appends without overwriting
    f.write("This line was appended.\n")

print("Line appended successfully.")
