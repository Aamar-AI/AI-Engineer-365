# Project 4 - Business Profit Analyzer
# Collect Data from Business like: Cost, Expenses, Revenue and tax perecentage
# and Calculate the Profit or Loss Report

def main():

    # 1. Collecting data from business, Name, Cost, Expenses, Revenue and tax perecentage

    owner_name = input("Owner Name? ").strip().title()
    business_name = input("What is your Business Name? ").strip().title()
    monthly_revenue = float(input("What is your Monthly Revenue? "))
    products_cost = float(input("Substotal of Products/Materials cost? "))
    employee_cost = float(input("Subtotal of Employee's Salaries? "))
    rent = float(input("Rent of your Shop/Office/Building? "))
    other_expenses = float(input("Subtotal of other Expenses? "))
    tax_percentage = float(input("What is the tax percentage you pay? "))

    # 2. Calculate Profit or Loss details using reusable functions

    operating_expenses = calculate_total_expenses(products_cost, employee_cost, rent, other_expenses)
    profit_before_tax = calculate_profit_before_tax(monthly_revenue, operating_expenses)
    tax_amount = calculate_tax_amount(profit_before_tax, tax_percentage)
    net_profit = calculate_net_profit(profit_before_tax, tax_amount)
    annual_revenue = calculate_annual_revenue(monthly_revenue)
    annual_net_profit = calculate_annual_net_profit(net_profit)

   # 3.  Display the completed profit and loss report

    line()
    print("              BUSINESS PROFIT OR LOSS REPORT")
    line()
    print()
    print(f"Owner: {owner_name}")
    print(f"Business: {business_name}")
    print()
    print(f"Monthly Revenue: {monthly_revenue:,.2f}")
    print(f"Operating Expenses: {operating_expenses:,.2f}")
    print(f"Profit Before Tax: {profit_before_tax:,.2f}")
    print(f"Tax Amount: {tax_amount:,.2f}")
    print(f"Net Profit: {net_profit:,.2f}")
    print()
    print(f"Annual Revenue: {annual_revenue:,.2f}")
    print(f"Annual Net Profit: {annual_net_profit:,.2f}")
    print()
    line()


def calculate_total_expenses(cost, salary, rent, other):
    return cost + salary + rent + other

def calculate_profit_before_tax(revenue, expense):
    return revenue - expense

def calculate_tax_amount(profit, tax):
    return profit * tax / 100

def calculate_net_profit(profit, tax):
    return profit - tax

def calculate_annual_revenue(revenue):
    return revenue * 12

def calculate_annual_net_profit(net):
    return net * 12

def line():
    print("==========================================================")


main()
