# THIS FILE WILL CRASH ON PURPOSE - that's the point!
# It shows what goes wrong when you use print() instead of return
# when you actually need to USE the result later.

def add_numbers(a, b):
    print(a + b)          # only displays the answer, doesn't send it back


result = add_numbers(3, 4)          # result stores None, NOT 7
print("Double the result:", result * 2)   # this line will crash

# ERROR you will see:
# TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
#
# WHY: add_numbers never used 'return', so Python automatically
# gives back None. You cannot do maths with None.
