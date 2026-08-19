def main():
    hour_worked = float(input("hours you worked? "))
    rate_per_hour = float(input("What is rate per hour? "))
    pay = calculate_pay(hour_worked, rate_per_hour)
    print(f"Total salary is: {pay:,.2f}")

def calculate_pay(hours, rate):
    return hours * rate

main()