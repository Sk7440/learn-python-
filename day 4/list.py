# Mutable -- value change after creation
# duplicates -- same value occuring multiple times
# Ordered -- values maintain a specific order
# Hetreogenous -- can contain different data types of elements
# for creating list u have to use square brackets [] and separate the values with commas.


a=[1,2,3,4,5,6,"hello",True,False,1.2]



# list travesing and methods

# 1st way using 
# acces through index
for i in range(len(a)):
    print(a[i])
    
    
    
# 2nd way
# access diractly on value
for i in a:
    print(i)

 # Methods
 
 # which is dfiened in class list and can be used to perform various operations on list.
 
 print(dir(list))  # it will give all the methods which can be used on list.
 
 # Append() -- it is used to add a single element at the end of the list.
 # clear() -- it is used to remove all the elements from the list.
 # dundar methods -- it is used to perform various operations on list.
 # insert() -- it is used to add a single element at the specific index of the list.
 # pop() -- it is used to remove the last element from the list.
 # index() -- it is used to find the index of the specific element in the list.
 # sort() -- it is used to sort the elements of the list in ascending order.
 # clear() -- it is used to remove all the elements from the list.
 

 