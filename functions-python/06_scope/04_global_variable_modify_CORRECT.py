# The CORRECT way to modify a global variable inside a function:
# use the 'global' keyword to tell Python "don't make a local copy,
# use the actual global one"

count = 0     # global variable


def increase_count():
    global count        # tells Python: use the GLOBAL 'count'
    count = count + 1
    print(count)


increase_count()
increase_count()
print("Final count:", count)

# ------------------------------------------------------
# TRY IT YOURSELF (predict before running):
#
# total = 100
# def spend(amount):
#     total = total - amount
#     print(total)
# spend(20)
#
# What do you think happens? Why? Fix it using 'global'.
# ------------------------------------------------------
