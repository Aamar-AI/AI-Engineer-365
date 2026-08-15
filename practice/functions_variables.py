# CS50P Week 0 - Functions and Variables
# Practice: print(), input(), variables, arguments, f-strings, and string methods


# 1. print() function
# print() is a function.
# "Hello, World" is an argument passed to the function.
# Displaying text on the screen is a side effect of calling print().

print("Hello, World")


# 2. Variables
# A variable gives us a name that refers to a value.

name = "Aamar Liaqat"
print(name)


# 3. User input
# input() asks the user for information.
# The value entered by the user is stored in the variable name.

name = input("What is your name? ")
print(name)


# 4. Printing text with a variable
# print() can receive multiple arguments separated by commas.

print("Hello,", name)


# 5. Printing on separate lines

print("Hello,")
print(name)


# 6. Joining strings with +
# The space after the comma is included inside the string.

print("Hello, " + name)


# 7. Changing the ending of print()
# By default, print() ends with a new line.
# end="" changes that behavior.

print("Hello, ", end="")
print(name)


# 8. Using an f-string
# An f-string lets us insert a variable directly inside a string.

print(f"Hello, {name}")


# 9. Using quotation marks inside a string
# Single quotes outside allow double quotes to appear inside the string.

print('Hello, "World"')
print("Hello, \"World\"")


# 10. String methods
# strip() removes whitespace from the beginning and end of a string.

name = name.strip()
print("Hello,", name)

# capitalize() capitalizes the first character.

name = name.capitalize()
print("Hello,", name)

# title() capitalizes the beginning of each word.

name = name.title()
print("Hello,", name)


# 11. Chaining string methods
# Methods can be applied one after another.
# strip() removes surrounding whitespace and title() formats the words.

name = name.strip().title()
print("Hello,", name)
