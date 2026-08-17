# 1. Collecting the info from the user

full_name = input("What is your full name? ").strip().title()
monthly_income = float(input("What is your monthly income? "))
rent = float(input("what is the rent of your house? "))
food_expense = float(input("What is your food expense? "))
transport_expense = float(input("What is your transport expense? "))
other_expenses = float(input("What are the other expenses? "))
saving_percentage = int(input("What is your saving percentage? "))

# 2. # 2. Perform the required calculations

print()
total_expenses = round(rent + food_expense + transport_expense + other_expenses, 2)
money_left_after_expenses = round(monthly_income - total_expenses, 2)
saving_amount = (money_left_after_expenses * saving_percentage / 100)
money_left_after_saving = round(money_left_after_expenses - saving_amount, 2)

# 3. Display the financial report

print()
print("=================================================")
print("           PERSONAL FINANCIAL REPORT")
print("=================================================")
print()
print(f"Name: {full_name}")
print(f"Monthly Income: {monthly_income:,.2f}")
print(f"Total Expenses: {total_expenses:,.2f}")
print(f"Money After Expenses: {money_left_after_expenses:,.2f}")
print(f"Saving Percentage: {saving_percentage}%")
print(f"Saving Amount: {saving_amount:,.2f}")
print(f"Money After Saving: {money_left_after_saving:,.2f}")
print()
print("=================================================")
