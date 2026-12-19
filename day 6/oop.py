# oop
# we have lernt #
# imperative Approach
a=12
b=13
a+b
# there is problem with this approach if we add to another variable c then we have to write a+b+c and so on

# solution of this is functional approach as well as oop
#functional Approach
def add(a,b):
    return a+b

print(add(12,13))


#oop approach
#class Addition:
 #   def __init__(self,a,b):
  #      print(a+b)
  
# when we declare variable inside class it is called attribute
# when we declare function inside class it is called method

class Factory:
        a=12 #Attribute
        
        def add(self): #method
            print("hello")
        print("hello iam intialized")
print(Factory().a)    # to call attribute we have to create object of class and then call attribute using object

print(Factory().add(13)) # to call method we have to create object of class and then call method using object
        