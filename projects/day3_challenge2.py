# 1. Creating PERSONAL PROFILE

name = input("What is your Full Name? ")
city = input("What is your City name? ")
age = input("How old are you? ")
fav_food = input("What is your favorite food? ")
fav_hobby = input("What is your favorite hobby? ")

name = name.strip().title()
city = city.strip().title()
fav_food = fav_food.strip().title()
fav_hobby = fav_hobby.strip().title()

print()
print("========================")
print("     PERSONAL PROFILE")
print("========================")
print(f"Name: {name}")
print(f"City: {city}")
print("Age: ", end="")
print(age)
print(f"Favorite Food: {fav_food}")
print(f"Hobby: {fav_hobby}")

print()
print(f"Hello, {name}!")
print("You are", age, "years old and living in", end=" ")
print(city)
print(f"You enjoy {fav_food} and your hobby is {fav_hobby}")
