num = int(input("Enter a number: "))

if num <= 1:
    print("Not a Prime Number")

else:
    count = 0

    for i in range(2, num):
        if num % i == 0:
            count = count + 1
            break

    if count == 0:
        print("Prime Number")
    else:
        print("Not a Prime Number")