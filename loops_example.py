print("For loop - numbers 1 to 5:")
for i in range(1, 6):
    print(i, end=" ")
print()

print("For loop - items in a list:")
animals = ["cat", "dog", "bird"]
for animal in animals:
    print(animal)

print("While loop - countdown from 5:")
count = 5
while count > 0:
    print(count, end=" ")
    count = count - 1
print()
print("Done!")
