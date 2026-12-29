import math

radius = float(input("Enter the radius of circle: "))

area = math.pi * radius * radius
circumference = 2 * math.pi * radius

print("Area of circle =", round(area, 2))
print("Circumference of circle =", round(circumference, 2))
