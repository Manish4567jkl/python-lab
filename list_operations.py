numbers = [5, 3, 8, 1, 9, 2, 7]

print("Original list:", numbers)
print("Max:", max(numbers))             # max() returns the largest value
print("Min:", min(numbers))             # min() returns the smallest value
print("Sum:", sum(numbers))             # sum() adds all elements

numbers.sort()                          # sort() arranges list in ascending order (in-place)
print("Sorted (ascending):", numbers)

numbers.sort(reverse=True)             # reverse=True sorts in descending order
print("Sorted (descending):", numbers)

numbers.reverse()                      # reverse() flips the list order in-place
print("Reversed list:", numbers)

even = [x for x in numbers if x % 2 == 0]   # list comprehension to filter even numbers
odd  = [x for x in numbers if x % 2 != 0]   # list comprehension to filter odd numbers
print("Even numbers:", even)
print("Odd numbers:", odd)
