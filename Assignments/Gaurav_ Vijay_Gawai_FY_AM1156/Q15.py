values = input("Enter numbers separated by spaces: ")

numbers = [float(x) for x in values.split()]

if len(numbers) > 0:
    largest = max(numbers)
    smallest = min(numbers)
    total = sum(numbers)
    average = total / len(numbers)

    print("Largest number =", largest)
    print("Smallest number =", smallest)
    print("Sum =", total)
    print("Average =", average)

else:
    print("The list is empty")