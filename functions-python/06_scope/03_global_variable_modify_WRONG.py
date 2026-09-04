# THIS FILE WILL CRASH ON PURPOSE - that's the point!
# Shows what happens when you try to CHANGE a global variable
# inside a function WITHOUT using the 'global' keyword.

count = 0     # global variable


def increase_count():
    count = count + 1   # Python treats this 'count' as LOCAL -> error
    print(count)


increase_count()

# ERROR you will see:
# UnboundLocalError: local variable 'count' referenced before assignment
#
# WHY: because there is a line inside the function that ASSIGNS to
# count, Python decides count is local to this function for its
# entire body - including the "count + 1" part, before it has a value.
