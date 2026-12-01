# Q4. Module – 4 Marks
# Create a separate module named bill.py.

# Create a function calculate_bill(amount):
# - If amount is above 5000, give a 10% discount.
# - Otherwise, give a 5% discount.
# - Return the final bill amount.

def calculate_bill(amount):
    if amount > 5000:
        discount = amount * 10 / 100
    else:
        discount = amount * 5 / 100

    final_amount = amount - discount
    return final_amount

    