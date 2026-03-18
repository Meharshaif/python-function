#What is function?
#A function is a block of code that runs only when it is called.

# Why use function?

#1. Avoid repeating code.
#2. Makes program clean & organized
#3. Easy to debug and reuse

#Syntax:
#def funvtion_name():
    #code

#ex:
# def greet():
#    print("Hello student")
# greet()

#function with parameters
#used to pass values
# def greet(name):
#     print(f"Hello{name}")
# greet()
# greet("shreyarth")
# greet("AICW")

#Task 1:
# def add(a, b):
#     return a + b

# result = add(2, 3)
# print(result)

#Task 2:
# num = int(input("Enter a number: "))

# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"
# result = check_even_odd(num)
# print(result)
# check_even_odd(4)
# check_even_odd(7)

#Task 3:
#create a function to find the factorial of a number.

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# # Example
# num = int(input("Enter a number: "))
# print("Factorial:", factorial(num))

#Task 4:
#create a function to find maximum of three number.

# def maximum(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c

# # User input
# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))
# z = int(input("Enter third number: "))

# print("Maximum number is:", maximum(x, y, z))

#Task 5:
##create a function to check if a string is palindrome.
# def is_palindrome(s):
#     return s == s[::-1]

# text = input("Enter string: ")
# if is_palindrome(text):
#     print("Palindrome")
# else:
#     print("Not Palindrome")

#Task 6:
#Create a function to calculate the area of circle
def area_of_circle(radius):
    return 3.14 * radius * radius

r = float(input("Enter radius: "))
print("Area of circle:", area_of_circle(r))