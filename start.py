def calculate_electricity_bill(units):
   
    if units <= 100:
        total_bill = units * 50
    else:
        total_bill = units * 75
    
    return total_bill

try:
    consumed_units = float(input("Enter the number of units consumed: "))

    if consumed_units < 0:
        print("Units cannot be negative.")
    else:
        
        bill_amount = calculate_electricity_bill(consumed_units)
        print(f"Your total electricity bill is: {bill_amount} naira")

except ValueError:
    print("Please enter a valid numerical value for units.")