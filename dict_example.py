student = {
    "name": "Alice",
    "age": 20,
    "grade": "A"
}

print("Name:", student["name"])        # accessing value using key
print("Age:", student["age"])
print("Grade:", student["grade"])

student["age"] = 21                    # updating an existing key's value
print("Updated age:", student["age"])

student["city"] = "New York"           # adding a new key-value pair to the dictionary
print("All keys:", list(student.keys()))       # keys() returns all keys in the dictionary
print("All values:", list(student.values()))   # values() returns all values in the dictionary

del student["grade"]                   # del removes a key-value pair from the dictionary
print("After deleting grade:", student)
