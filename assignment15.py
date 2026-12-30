numbers = [float(x) for x in input("Numbers separated by spaces: ").split()]
if numbers:
    print("Largest:", max(numbers))
    print("Smallest:", min(numbers))
    print("Sum:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))
else:
    print("The list is empty")