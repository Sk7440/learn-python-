# TYPE CONVERSION


# Type conversion is the process of converting one data type to another data type in Python.

# converting string to integer
num1 = "10"
num2 = int(num1)
print(num2) # output: 10
print(type(num2)) # output: <class 'int'>


# converting integer to string
num3 = 20
num4 = str(num3)
print(num4) # output: 20
print(type(num4)) # output: <class 'str'>

# converting string to float
num5 = "10.5"
num6 = float(num5)
print(num6) # output: 10.5
print(type(num6)) # output: <class 'float'>

#converting any data type to boolean
num7 = 0
num8 = bool(num7)
print(num8) # output: False
print(type(num8)) # output: <class 'bool'>

num9 = 1
num10 = bool(num9)
print(num10) # output: True
print(type(num10)) # output: <class 'bool'>


# point to be noted 

# there are some values which are considered as False in python
# These include: 0, None, False, empty strings, empty lists, empty tuples, and empty dictionaries.
# 0
# false
# None
# "" (empty string)
# [] (empty list)
# () (empty tuple)
# {} (empty dictionary)

