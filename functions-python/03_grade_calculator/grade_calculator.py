# Rebuilding the Grade Calculator (from the Loops & Conditions session)
# as a REUSABLE function.
#
# Notice: we write the grading logic ONCE, and reuse it for as many
# students as we want, without copy-pasting the if-elif-else block.

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


print("Riya's grade:", calculate_grade(82))
print("Aman's grade:", calculate_grade(55))
print("Zoya's grade:", calculate_grade(93))

# ------------------------------------------------------
# TRY IT YOURSELF:
# Add 3 more students with their own marks and print their grades.
# Then try calling calculate_grade() with a negative number or a
# number above 100 - what happens? Should the function handle that?
# ------------------------------------------------------
