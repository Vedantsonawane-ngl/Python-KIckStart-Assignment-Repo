#Python Assignment: Basic Programs

#Q1. Print your name, class and college on separate lines.

#Code:
print("Name: Nishant Shivaji Shinde ")
print("Class: FY AIML")
print("College: ZCOER")

#Output:
Name: Nishant Shivaji Shinde
Class: FY 
College: ZCOER


#Q2. Take two numbers and print their sum, difference, product and quotient.

#Code:
a = float(input("First number: "))
b = float(input("Second number: "))
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Quotient:", a / b if b != 0 else "Cannot divide by zero")

#Output:
First number: 10
Second number: 5
Sum: 15.0
Difference: 5.0
Product: 50.0
Quotient: 2.0


#Q3. Calculate the area and circumference of a circle.

#Code:
import math

r = float(input("Radius: "))
print("Area:", round(math.pi * r ** 2, 2))
print("Circumference:", round(2 * math.pi * r, 2))

#Output:
Radius: 7
Area: 153.94
Circumference: 43.98


#Q4. Calculate simple interest.

#Code:
p = float(input("Principal: "))
r = float(input("Rate: "))
t = float(input("Time (years): "))
print("Interest =", p * r * t / 100)

#Output:
Principal: 10000
Rate: 5
Time (years): 2
Interest = 1000.0


#Q5. Swap the values of two variables.

#Code:
a = input("a: ")
b = input("b: ")
print("Before:", a, b)
a, b = b, a
print("After:", a, b)

#Output:
a: 10
b: 20
Before: 10 20
After: 20 10


#Q6. Check whether a number is even or odd.

#Code:
n = int(input("Number: "))
print("Even" if n % 2 == 0 else "Odd")

#Output:
Number: 7
Odd


#Q7. Find the largest of three numbers.

#Code:
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
print("Largest:", max(a, b, c))

#Output:
a: 10
b: 25
c: 15
Largest: 25.0


#Q8. Check whether a year is a leap year.

#Code:
y = int(input("Year: "))
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")

#Output:
Year: 2024
L#
eap year


#Q9. Print the grade for marks out of 100.

#Code:
marks = float(input("Marks out of 100: "))
if not 0 <= marks <= 100:
    print("Invalid marks")
elif marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("Fail")

#Output:
Marks out of 100: 85


#Q10. Print the multiplication table of a number up to 10.

#Code:
n = int(input("Number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

#Output:
Number: 5
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50


#Q11. Find the factorial of a number using a loop.

#Code:
n = int(input("Number: "))
if n < 0:
    print("Enter a non-negative integer")
else:
    result = 1
    for i in range(2, n + 1):
        result *= i
    print(result)

#Output:
Number: 5
120


#Q12. Print the first n terms of the Fibonacci series.

#Code:
n = int(input("Number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

#Output:
Number of terms: 7
0 1 1 2 3 5 8


#Q13. Check whether a number is prime.

#Code:
n = int(input("Number: "))
is_prime = n > 1
for i in range(2, int(n ** 0.5) + 1 if n > 1 else 2):
    if n % i == 0:
        is_prime = False
        break
print("Prime" if is_prime else "Not prime")

#Output:
Number: 13
Prime


#Q14. Check whether a string is a palindrome, ignoring case.

#Code:
text = input("String: ").lower()
print("Palindrome" if text == text[::-1] else "Not a palindrome")

#Output:
String: Madam
Palindrome


         
#Q15. Find the largest, smallest, sum and average of a list of numbers.

#Code:
numbers = [float(x) for x in input("Numbers separated by spaces: ").split()]
if numbers:
    print("Largest:", max(numbers))
    print("Smallest:", min(numbers))
    print("Sum:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))
else:
    print("The list is empty")

#Output:
Numbers separated by spaces: 10 20 30 40
Largest: 40.0
Smallest: 10.0
Sum: 100.0
Average: 25.0
