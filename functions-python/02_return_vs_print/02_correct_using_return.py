# The CORRECT version - using return instead of print
# Now the function's answer can actually be stored and reused

def add_numbers(a, b):
    return a + b


result = add_numbers(3, 4)                # result now stores 7
print("Double the result:", result * 2)   # works! 7 * 2 = 14

# ------------------------------------------------------
# TRY IT YOURSELF:
# Rewrite your multiply(a, b) function from the basics folder
# to use return instead of print. Then try:
#   answer = multiply(4, 5)
#   print("Result plus 10:", answer + 10)
# ------------------------------------------------------
