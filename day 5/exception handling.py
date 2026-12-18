#Errors 
# like 
# syntax error
# indentation error
# tab error
# all those thing except this error are exceptions

# exception
# the term that cannot be handled by the program is called exception

# zreo division error   
a=10
b=0
print(a/b) # output: ZeroDivisionError: division by zero
# flow of program is stopped when exception occurs


# need to know some keywords to handle exception
# try - wrap the block that may cause exception
# except- handle the exception
# finally - run code n matter what there is xception or not
# raise-manually raise an exception
# else - run code onlly when there is no exception

# a= int(input("Enter a number: "))
# b= int(input("Enter another number: "))

# try:
#     print(a/b)
# #except ZeroDivisionError:
#    # print("Error: Division by zero is not allowed.")
# except Exception as e:
#     print("An error occurred:", e)
# else:
#     print("No exception occurred.")
# finally:
#     print("This will always be executed.")


age=int(input("Enter your age: "))
if age<18:
    raise ValueError("Age must be at least 18.")
else:
    print("You are eligible to vote.")
    print("voting is a right of every citizen")
except Exception as err:
    print(f"An error occurred:", err)
    
print("Program continues after exception handling.")