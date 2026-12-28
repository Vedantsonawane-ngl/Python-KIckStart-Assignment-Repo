n = int(input("Number: "))

is_prime = n > 1

for i in range(2, int(n ** 0.5) + 1 if n > 1 else 2):
    if n % i == 0:
        is_prime = False
        break

if is_prime:
    print("Prime")
else:
    print("Not prime")