print("Even numbers and their squares")

total = 0
for number in range(2, 11, 2):
    square = number ** 2
    total += square
    print(f"{number} squared is {square}")

print(f"Sum of the squares: {total}")
