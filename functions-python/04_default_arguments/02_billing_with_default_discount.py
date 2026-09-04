# Combining a REQUIRED parameter with a DEFAULT parameter
# Required parameters must always come first, defaults after.

def calculate_bill(amount, discount=0):
    final = amount - (amount * discount / 100)
    print("Final amount: Rs.", final)


calculate_bill(500)         # no discount given -> discount = 0
calculate_bill(500, 10)     # 10% discount applied

# ------------------------------------------------------
# TRY IT YOURSELF:
# Write calculate_bill(amount, tax=5) that ADDS a tax percentage
# instead of subtracting a discount. Call it once without a tax
# argument, and once with a custom tax value.
# ------------------------------------------------------
