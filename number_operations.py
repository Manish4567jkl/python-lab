n = int(input("Enter a number: "))

reversed_num = int(str(n)[::-1])    # slice [::-1] reverses the string form of the number
print("Reversed number:", reversed_num)

digits = str(n)
total = 0
for d in digits:
    total = total + int(d)
print("Sum of digits:", total)      # adds each digit one by one

count = len(str(n))
print("Number of digits:", count)  # len() on string form gives digit count

if n == reversed_num:
    print(n, "is a palindrome number")
else:
    print(n, "is not a palindrome number")
