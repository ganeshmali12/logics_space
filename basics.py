pattern = "to pursue your dreams you have to work hard."
print (len(pattern))
print(pattern[6:14:3])


#escape sequences
# \n 
# \'
# \"
# \\

pattern="my name is \"ganesh"
print(pattern)
pattern='my name is \'ganesh'
print(pattern)
pattern="my name is \\ganesh"
print(pattern)
pattern="my name is ganesh"
print(pattern)
pattern.upper()
#index in finding the index of the string and find() is also work same at here.
print(pattern.index("ganesh"))
print(pattern.count("ganesh"))
print(pattern.replace("i","j"))
# in is identifty the string is present or not in the given string.output in ture or false

print ("ganesh" in pattern)
print("yesh " in pattern)
#strip() is used to remove the white spaces in the string. rstrip() for remove form right side and lstrip for removing form left side.
print(pattern.rstrip())


number = 10 
print(number < 8 )

