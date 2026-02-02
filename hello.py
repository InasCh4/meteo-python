import math
# Multi-line strings
my_long_string = """
hello ines.
How are you doing today?
I hope you're learning a lot about Python strings!
"""
print(my_long_string)

my_name = """
inas.
CHABLA! 
how are you doing today?
"""
print(my_name)
# String concatenation and length
first_name = "Ines"
last_name = "Chabla"
full_name = first_name + " " + last_name
print(full_name)
print("Hello, " + full_name + "!")
print(len(full_name))

long_dash = "-" * 19
print(long_dash)
print(len(long_dash))
# Logical operators
age = 14 
is_18 = age == 18
print("Can vote:", is_18)
# Comparison operators
age = 25
has_license = True
can_drive = age >= 18 and has_license
print("Can drive:", can_drive)

is_adult = age >= 18
is_child = not is_adult
print(is_child)
# Using f-strings
name = "ines"
age = "21"
result = f"hey i am {name} and i am {age}"
print(result)

# String methods
text = "Python Programming"
formatted_text = f"{text:^01}"
print(formatted_text)
print(text.lower())
print(text.upper())
print(text.title())

name = "InEs"
name.lower()
name.upper()
name.title()

messy = "   too many spaces   "
print(messy)
cleaned = messy.strip()
print(cleaned)

message = "I love Python"
# Check if something exists
print("Python" in message)   
print("Java" in message)
print(message.startswith("I"))
print(message.startswith("J"))
print(message.endswith("Python"))
# Find position
print(message.find("Python"))
# Count occurrences
print(message.count("Python"))  
#replace
new_message = message.replace("Python", "JavaScript")
print(new_message)

text = "It's Python"
print(text)
escaped_text = 'It\'s Python'
print(escaped_text)

#if statements 
Temperature = 20
if Temperature > 30:
    print("It's a hot day")
    print("Drink plenty of water")
else:
    print("It's not a hot day")

# More complex if-elif-else
Temperature = 15
if Temperature > 30:
    print("It's a hot day")
elif Temperature > 20:
    print("It's a warm day")
elif Temperature > 10:
    print("It's a cool day")
else:
    print("It's a cold day") 

   
# Grading system
score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

complex_number = (1 + 2j)
print("Complex Number:", complex_number)
print("Real Part:", complex_number.real)
print("Imaginary Part:", complex_number.imag)
print("Magnitude:", abs(complex_number))
print("Conjugate:", complex_number.conjugate())
# Arithmetic operations with complex numbers
num1 = (2 + 3j)
num2 = (1 + 4j)
sum_result = num1 + num2
print("Sum:", sum_result)
diff_result = num1 - num2
print("Difference:", diff_result)
prod_result = num1 * num2
div_result = num1 / num2
print("Product:", prod_result)
print("Division:", div_result)

# Translation table example
secret = 'xzwoy thx uilxzcx'
x = 'zxawu'
y = 'neojs'
table = secret.maketrans(x, y)
print(secret.translate(table))

# Nested if statements
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")


# For loop example
# Iterating over a list
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print("I like", fruit)    
# Iterating over a range of numbers
for num in range(2, 10, 2):
    print(num)    
# Iterating over characters in a string
for letter in "Ines":
    print(letter)    

# Multiplication table
n = int(input("Nombre : "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)

#list methods 
fruits = ["apple", "banana", "cherry", "date"]
last = fruits.pop() 
print(fruits)
print( last)

# Attempting to modify a string
S = "python"
S[0] = "P"  # This will raise an error because strings are immutable
print(S)
# Using dictionary get method
person = {"name": "Alice", "age": 30, "city": "New York"}
print(person.get("name"))
print(person.get("job", "Unknown"))
print(person)
del person["name"]
print(person.items()) 

# Creating an empty tuple
empty = ()

#tuple with items
coordinates = (10.0, 20.0)
print(coordinates)
colors = ("red", "green", "blue")
print(colors)
# Accessing tuple elements
print(coordinates[0]) 
print(colors[1])
# Nested tuples
nested = (1, 2, (3, 4), 5)
print(nested[2][1])  # Output: 4
# Tuple unpacking
point = (5, 10)
x, y = point
print("x:", x)


# Function definition and calls
def greet():
    print("Hello, world!")
    print("Welcome to Python!")

# Call the function
greet()
# Call it multiple times
def say_goodbye():
    print("Goodbye!")
    print("See you later!")

# Call it multiple times
say_goodbye()
say_goodbye()
say_goodbye()

# Global variable example
counter = 0  # Global variable

def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

increment()
increment()
print(counter)  # 2

def greet(name):
    print(f"Hello, {name}!")
    # No return statement

greet(name="ines")
greet("Bob")
result = greet("Alice")  # Prints: Hello, Alice!
print(result)  # None

#date and time module
import datetime
today = datetime.date.today()
print(today)
now = datetime.datetime.now()
print(now)
# Get current working directory
import os
current_dir = os.getcwd()
print(current_dir)

# JSON data
import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)
print(json_string)





#API request example 
import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url) #response[200 = ok]
data = response.json()
print(data)
type(data)
data.keys()
data["current"]
type(data["current"])
data["current"]["temperature_2m"]
current_temp = data["current"]["temperature_2m"]
print(f"The current temperature is {current_temp}°C")


#now with a function & an API using parameters
import requests

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']
 
# Get temperature for different cities
chabet_ameur_temp = get_weather(36.6371, 3.6947)
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Chabet Ameur: {chabet_ameur_temp}°C")
print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")




import matplotlib.pyplot as plt

plt.plot([1,2,3], [10,20,15])
plt.show()
