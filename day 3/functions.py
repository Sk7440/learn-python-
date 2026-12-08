# functions are the reusable pieces of code that can be called multiple times in a program. They help to break down complex problems into smaller, manageable parts. Functions can take inputs, perform operations, and return outputs. 
# built in functions are those that are already defined in Python, such as print(), len(), and type(). User-defined functions are those that are created by the programmer to perform specific tasks.
# we can alsoo define functions by ourselve

# def name():
   # print("Hello, World!")
   
# prameter and arguments 


# parameters
# the thing u accept in the function is called parameter. it is a variable that is used to pass information into a function.

# araguments
# the thing you provide to parameters.
# the value that is passed to the function when it is called is called an argument. it is the actual value that is passed to the function when it is called.    

# def sum(a, b):
    # print(f"The sum of {a} and {b} is {a + b}")
    # sum(5,10)
    
# types of Arguments
# mainly 3 types of arguments are used in python functions. they are:
# 1. Positional Arguments
    # discussed above
    
# 2.keyword Arguments
# in this type of argument, the order of the arguments does not matter. we can specify the name of the parameter along with its value while calling the function. this makes the code more readable and easier to understand.

# def greet(name,age):
    # print(f"Hello {name}, you are {age} years old.")
# greet(age=25,name="John") here age=25 and name="John" are keyword arguments. we can also use positional arguments along with keyword arguments while calling the function. but the positional arguments should come before the keyword arguments.

# default arguments
# in this type of argument, we can provide a default value to the parameter. if the argument is not provided while calling the function, the default value will be used. this is useful when we want to provide a default behavior for a function.
# def greet(name,age=14):
    # print(f"Hello {name}, you are {age} years old.")
# greet("John") here age=14 is a default argument. if we call the function without providing the age argument, the default value of 14 will be used.

# use of return in function 

