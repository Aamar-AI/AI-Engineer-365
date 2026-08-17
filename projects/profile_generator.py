# 1. Ask user for the following details

full_name = input("What is your full name? ").strip().title()
city = input("What is your city name? ").strip().title()
current_age = int(input("What is your age? "))
profession = input("What is your profession? ").strip().title()
fav_skill = input("What is your favorite skill? ").strip().title()
experience = int(input("How many years of experience do you have? "))

first_name, last_name = full_name.split(" ")


# 2. Defining my own functions

def line():
    print("===========================================")


def greeting():
    print(f"Hello, {first_name}")


def age(years):
    return years + 5


# 3. Display the personal profile

print()

line()
print("             PERSONAL PROFILE")
line()

print()
print(f"Name: {full_name}")
print(f"City: {city}")
print(f"Current Age: {current_age}")
print(f"Age in 5 Years: {age(current_age)}")
print(f"Profession: {profession}")
print(f"Favorite Skill: {fav_skill}")
print(f"Experience: {experience} years")

print()

greeting()
print("Welcome to your professional profile")

line()