n = int(input("Enter a number: "))

digits = str(n)
power = len(digits)
total = 0

for d in digits:
    total = total + int(d) ** power

if total == n:
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")
