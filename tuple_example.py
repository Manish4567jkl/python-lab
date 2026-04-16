colors = ("red", "green", "blue", "yellow")

print("Tuple:", colors)
print("First element:", colors[0])     # indexing [0] accesses element at position 0
print("Last element:", colors[-1])     # negative index [-1] accesses the last element
print("Sliced tuple:", colors[1:3])    # slice [start:stop] extracts a portion of the tuple
print("Length:", len(colors))

for color in colors:
    print(color)
