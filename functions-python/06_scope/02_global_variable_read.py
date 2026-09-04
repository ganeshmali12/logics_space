# A global variable (created outside all functions) CAN be
# read freely from inside any function.

college_name = "IMCA College"   # global variable


def show_college():
    print("Welcome to", college_name)   # reading the global variable


show_college()
