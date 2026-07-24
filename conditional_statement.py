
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




