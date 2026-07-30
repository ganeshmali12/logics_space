#functions define with the def keywords 

def add_number(a,b):
    a =12
    b=12
    c=a+b
    return c

numbers = add_number(1,2)
print (numbers)


# function for multiplcation
def multiplication(*numbers):
    total = 1
    for n in numbers:
        total *= n
    return total  

print(multiplication(599,67,87,98))  