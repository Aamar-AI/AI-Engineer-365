# Project 3: Freelance Invoice Generator
# Collects freelancer and project information, calculates payment details,
# and generates a formatted client invoice.

def main():

    # Collect freelancer, client, and project information

    full_name = input("What is your full name? ").strip().title()
    client_name = input("What is the client name? ").strip().title()
    project_name = input("What is the project name? ").strip().title()
    hours_work = float(input("Hours you worked? "))
    hourly_rate = float(input("what is the rate per hour? "))
    bonus_amount = float(input("What is the bonus amount? "))
    tax_percentage = float(input("What is the tax percentage? "))

    # Calculate payment details using reusable functions

    base_pay = calculate_base_pay(hours_work, hourly_rate)
    sub_total = calculate_sub_total(base_pay, bonus_amount)
    tax_amount = calculate_tax_amount(sub_total, tax_percentage)
    final_payment = calculate_final_payment(sub_total, tax_amount)

    # Display the completed invoice
    
    print("============================================")
    print("          FREELANCER INVOICE") 
    print("============================================")
    print()
    print(f"Name: {full_name}")
    print(f"Client: {client_name}")
    print(f"Project Name: {project_name}")
    print()
    print(f"Base Pay: {base_pay:,.2f}")
    print(f"Subtotal: {sub_total:,.2f}")
    print(f"Tax Amount: {tax_amount:,.2f}")
    print(f"Final Payment after Tax: {final_payment:,.2f}")
    print()
    print("============================================")
    
def calculate_base_pay(hours, rate):
    return hours * rate 

def calculate_sub_total(pay, bonus):
    return pay + bonus

def calculate_tax_amount(sub, tax):
    return sub * tax / 100

def calculate_final_payment(total, tax):
    return total - tax

main()

