square = lambda x: x ** 2          # lambda to calculate square of a number
print("Square of 5:", square(5))

add = lambda a, b: a + b           # lambda with two parameters
print("Sum of 3 and 4:", add(3, 4))

is_even = lambda n: n % 2 == 0     # lambda that returns True or False
print("Is 6 even?", is_even(6))
print("Is 7 even?", is_even(7))

numbers = [5, 2, 8, 1, 9, 3]
sorted_numbers = sorted(numbers, key=lambda x: x)          # lambda used as sorting key
print("Sorted ascending:", sorted_numbers)

sorted_desc = sorted(numbers, key=lambda x: -x)            # negative value reverses order
print("Sorted descending:", sorted_desc)

words = ["banana", "apple", "kiwi", "cherry"]
sorted_words = sorted(words, key=lambda w: len(w))         # sort strings by their length
print("Sorted by length:", sorted_words)
