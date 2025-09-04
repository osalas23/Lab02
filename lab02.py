name= "Othon Salas"
age= 27
height= 6.3
favorite_color= "red"

print (name)
print (age)
print (height)
print(favorite_color)

print (name, age, height, favorite_color)
print(f"Hello, my name is {name}. I'm {age} years old. I'm {height} in height. My favorite color is {favorite_color}.")
print(f"Hi! I am {age:f} years old.")

print(f"""
Name: {name}
Age: {age}
Height: {height}
Favorite Color: {favorite_color}
""")
r = int(input("Enter a circle radius: "))
import math
circle_area = math.pi * math.pow(r, 2)
print(f"Circle area with radius {r} is {circle_area}")
import math
print(f" The square root of my age is {math.sqrt(age)}")
print(f" sin of height: {math.sin(height)}")
print(f" cos of height: {math.cos(height)}")

sum = age + 5
difference = height - 4
product = age * height
quotient = age / 2
remainder = age / 3
power = age ** 2

print(f" The sum of my age and 5: {sum}")
print(f" The difference of my height and 4: {difference}")
print(f" The product of my age and height: {product}")
print(f" The quotient of my age and 2: {quotient}")
print(f" The remainder of my age divided by 3: {remainder}")
print(f" My age to the 2nd power: {power}")

temp_farenheit = float(input(f"{name} enter a temperature in Farenheit: "))
Celsius = (temp_farenheit - 32) * (5/9)
print(f"temp farenheit {temp_farenheit}°F in Celsius is {Celsius}°C")