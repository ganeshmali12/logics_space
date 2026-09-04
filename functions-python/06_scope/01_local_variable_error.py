# THIS FILE WILL CRASH ON PURPOSE - that's the point!
# Shows that a variable created INSIDE a function does not exist
# outside of it.

def calculate_area(length, width):
    area = length * width      # 'area' is LOCAL to this function
    return area


print(calculate_area(5, 4))
print(area)     # ERROR! 'area' does not exist out here

# ERROR you will see:
# NameError: name 'area' is not defined
