
name = input("what is your name?")
study_hours = float(input("study hours today?"))
current_day = int(input("number of the 365-day journey?"))
number_of_day_tomorrow = current_day + 1

print()
print("___ STUDY_SUMMARY ___")
print("Name:", name)
print("Study Hours:", study_hours)
print("Current Day:", current_day)
print("Tomorrow will be day:", number_of_day_tomorrow)

print()
print(type(name))
print(type(study_hours))
print(type(current_day))
print(type(number_of_day_tomorrow))