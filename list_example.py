fruits = ["apple", "banana", "cherry"]

fruits.append("mango")  # append() adds an item to the end of the list

fruits.remove("banana")  # remove() deletes the first matching value from the list

print("List:", fruits)
print("First item:", fruits[0])        # indexing [0] accesses element at position 0
print("Last item:", fruits[-1])        # negative index [-1] accesses the last element
print("Sliced list:", fruits[0:2])     # slice [start:stop] extracts a portion of the list
print("Length:", len(fruits))
