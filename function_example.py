def greet(name):
    print("Hello,", name)

def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

greet("Alice")

result = add(10, 5)
print("Sum:", result)

number = int(input("Enter a number: "))
if is_even(number):
    print(number, "is even")
else:
    print(number, "is odd")
