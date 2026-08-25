# Project 5: Personal Business Dashboard
# business input, Process, Define the right functions, 
# and Generate the Output as Personal Dashboard


def main():

    # 1. Collecting the require Data

    full_name = input("What is your Full Name? ").strip().title()
    city = input("City you live in? ").strip().title()
    monthly_salary = float(input("what's your monthly Income? "))
    monthly_expenses = float(input("Total monthly Expenses? "))
    freelance_hours = float(input("Hours you work as Freelancer? "))
    freelance_hourly_rate = float(input("Per hour rate? "))
    saving_percentage = float(input("What is your saving Percentage? "))
    daily_study_hours = float(input("Daily study hours? "))

    # 2. Now Calculating the require calculations

    freelance_income = claculate_freelance_income(freelance_hours, freelance_hourly_rate)
    total_monthly_income = calculate_monthly_income(monthly_salary, freelance_income)
    money_after_expense = calculate_money_after_expense(total_monthly_income, monthly_expenses)
    saving_amount = calculate_saving_amount(total_monthly_income, saving_percentage)
    money_after_saving = calculate_money_after_saving(money_after_expense, saving_amount)
    weekly_study_hours = calculate_weekly_study_hours(daily_study_hours)
    annual_income = calculate_annual_income(total_monthly_income)
    first_name, last_name = full_name.split(" ", 1)


    # 3. Display the complete Personal Dashboard

    line()
    print("                      PERSONAL DASHBOARD")
    line()
    print()
    print(f"Name: {full_name}")
    print(f"City: {city}")
    print()
    print(f"Monthly Salary: {monthly_salary:,.2f}")
    print(f"Freelance Income: {freelance_income:,.2f}")
    print(f"Total Monehtly Salary: {total_monthly_income:,.2f}")
    print(f"Monthly Expense: {monthly_expenses:,.2f}")
    print(f"Saving Amount: {saving_amount:,.2f}")
    print(f"Money After Saving: {money_after_saving:,.2f}")
    print()
    print(f"Daily Study Hours: {daily_study_hours:,.2f}")
    print(f"Weekly Study Hours: {weekly_study_hours:,.2f}")
    print()
    print(f"Annual Income: {annual_income:,.2f}")
    print()
    greet(first_name)
    line()

def claculate_freelance_income(hour, rate):
    return hour * rate

def calculate_monthly_income(salary, other):
    return salary + other

def calculate_money_after_expense(income, expense):
    return income - expense

def calculate_saving_amount(income, tax):
    return income * tax / 100

def calculate_money_after_saving(money, savings):
    return money - savings

def calculate_weekly_study_hours(daily):
    return daily * 7

def calculate_annual_income(income):
    return income * 12

def line():
    print("===================================================================")

def greet(name):
    print(f"Hello, {name}")



main()
