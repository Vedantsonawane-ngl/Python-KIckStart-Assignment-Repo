n = int(input("Number: "))
if n < 0:
    print("Enter a non-negative integer")
else:
    result = 1
    for i in range(2, n + 1):
        result *= i
    print(result)