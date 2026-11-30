# conditional Statements
# conditional statements are used to perform different actions based on different conditions.
# The most common conditional statements are if, elif, and else.

# if 
 # excecute a block of code if a specified condition is true
x = 10
if x > 5:
    print("x is greater than 5")

#else
# execute a block of code if the specified condition is false
x = 3
if x > 5:
    print("x is greater than 5")
else:
    print("x is not greater than 5")
    
    
#elif
# check multiple condition in sequence and execute a block of code as soon as one of the conditions is true
x = 6
if x > 10:
    print("x is greater than 10")
elif x > 5:
    print("x is greater than 5 but not greater than 10")
else:
    print("x is not greater than 5")