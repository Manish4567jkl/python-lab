value = input("Enter a word or number: ")

reversed_value = value[::-1]   # slice [::-1] reverses the string

if value == reversed_value:
    print(value, "is a palindrome")
else:
    print(value, "is not a palindrome")
