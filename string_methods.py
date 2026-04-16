name = input("Enter a string: ")

print("Uppercase:", name.upper())           # upper() converts all characters to uppercase
print("Lowercase:", name.lower())           # lower() converts all characters to lowercase
print("Length:", len(name))
print("Reversed:", name[::-1])             # slice [::-1] reverses the string
print("Replace:", name.replace("a", "@"))  # replace() swaps all occurrences of a character
print("Find 'a':", name.find("a"))         # find() returns index of first match, -1 if not found
print("Strip spaces:", "  hello  ".strip()) # strip() removes leading and trailing spaces
print("Split by space:", name.split(" "))  # split() breaks string into a list by delimiter
print("Starts with first char:", name.startswith(name[0]))  # startswith() checks beginning
print("Count 'a':", name.count("a"))       # count() counts how many times a value appears
