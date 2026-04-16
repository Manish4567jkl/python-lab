numbers = {1, 2, 3, 4, 5}

print("Set:", numbers)

numbers.add(6)          # add() inserts a single element into the set
print("After adding 6:", numbers)

numbers.remove(3)       # remove() deletes a specific element from the set (raises error if not found)
print("After removing 3:", numbers)

numbers.discard(10)     # discard() removes an element if present, does nothing if not found

print("Is 4 in set?", 4 in numbers)
print("Length:", len(numbers))
