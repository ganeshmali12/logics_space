
# if else conditon to check weather the given str is str or not 
condition = "ganesh mali"
if type(condition) is str:
    print("this is string")
    print("ganesh")
else:
 print ("this is not string")





#traditional way to use the if else statement  
Mangos = 94
if Mangos > 100:
    price = "higer"
elif Mangos > 95:
   price = "quite higer"
else:
   price = "affordable"
print(price)

# using ternary operator 

price = "higer" if Mangos > 100 else "afforable" 
print (price)


# type opreator
#type opreator and , or ,not so when we are using the and opreator we if the first condition is false it will not go for
# the other codition to check and if we are comparing the two differet datatype it will give us the typeerror.
name = "mali"
surname = "mali"
rollno = "52" # we have to compare the variable which have same datatype otherwise it will show us typeerror.
if name == surname and   surname >= rollno:
   print ("This is matching information ")
else:
   print ("this is not matching information")


## for loop   in the for loop in is a membership opertor there 
for number in range(0,31,3):     
      print("this is the table of there", number)

## for else loop 

successful = 25
for number in range (10):
   print ("this is a number")
   if successful >=28:
      print ("this is not a number")
      break
else:
    print("try all attempt but this is not a number")



rollno = int(input("inter your score:" ))
# for rollno in range():
if rollno >= 7:
    print(" this student is fail")
else:
    print("this student is pass")


## while statement 
# command = ""
# while command.lower() != "quit":
#    command = input(">")
#    print(command)


## practice the if condition
num = int(input("enter you number:"))
if num % 2 == 0:
   print("this is even number")
else:
    print("this is not an even number")

    