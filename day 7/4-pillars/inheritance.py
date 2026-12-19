# 1 - inheritance 

# it work betweeen the calsses

# inheritance allows a child class to inheriy attributes and method of parent class

# benifits of using inheritance 

# code reusability
# organized 
# easy to maintain and extend 



# syntax of inheritance 

class Factory1: # parent class/super class
    a="iam attribute mention inside factory"
    def hello(self):
        print("hello iam methos mentiond inside factory")
        
class Factory2(Factory1): # sub class # child class Factory2 is inheriting the parent class Factory1
    pass

obj=Factory2() # object of child class
print(obj.a) # accessing attribute of parent class using child class object



# constructor in inheritance

# cunstructor hota h parameters mangny ky lye

class Animal:
    def __init__(self,name):
        self.name=name
    
    def show(self):
        print(f"iam animal {self.name}")

class Human(Animal): # child class inheriting parent class
    def __init__(self,name,age):
        super().__init__(name) # super function is used to access the parent class constructor
        self.age=age
    def show(self):
        print(f"iam human {self.name} and my age is {self.age}")
    
animal1=Animal("dog")
human1=Human("john")

human1.show() # accessing method of parent class using child class object




# type of inheritance


# single inheritance

# as discussed above single inheritance is when a child class inherits from a single parent class


# multiple inheritance
class Animal:
    def __init__(self,name):
    pass

class Human:
    def __init__(self,age):
        pass
    
class Robots(human,Animal):
    name3="ato z"
    
obj=Robots()







# multilevel inheritance

# grandparent class -> parent class -> child class

class factory1:
    def __init__(self,material,zips):
        self.material=material
        self.zips=zips
    def show(self):
        print(f"iam factory {self.name}")
        
class factory2(factory1):
    def __init__(self,material,zips,colour):
        super().__init__(material,zips)
        self.colour=colour
    def show(self):
        print(f"iam factory {self.name} and my colour is {self.colour}")
        
class factory3(factory2):
    def __init__(self,material,zips,colour,pocket):
        super().__init__(material,zips,colour)
        self.pocket=pocket
    def show(self):
        print(f"iam factory {self.name} and my brand is {self.brand} and my colour is {self.colour}")
        
obj=factory3("cotton",5,"red","yes")



# heirarchical inheritance

# 1 class is inherited by multiple child classes

