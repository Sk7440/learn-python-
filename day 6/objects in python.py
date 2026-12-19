
class Factory:
        a=12 #Attribute
        
        def add(self): #method
            print("hello")
        print("hello iam intialized")
print(Factory().a)    # to call attribute we have to create object of class and then call attribute using object

print(Factory().add()) 
obj=Factory() # to call method we have to create object of class and then call method using object
# obj has all the power related to class Factory
# obj are the instance of our class Factory
obj.add() # to call method we have to create object of class and then call method using object
obj.a # to call attribute we have to create object of class and then call attribute using object