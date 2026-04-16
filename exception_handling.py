try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    result = a / b

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Please enter a valid number")

else:
    print("Result:", result)    # else runs only if no exception occurred

finally:
    print("Done.")              # finally always runs regardless of exception
