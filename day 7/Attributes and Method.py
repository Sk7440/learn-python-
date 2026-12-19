# Atrributes 

# types of Attributes

# -class Attributes
# noramal variable created inside class is called class Attributes

class car:
    wheels=4 # class Attributes
    
# - Instance Attributes
# Attributes creatd using an instance  like self.name self.age is known as instance attributes.
class car:
    wheels=4
    
    def __init__(self,color):
        self.color=color # Instance Attribute
        
        
# type of Methods

#Instance Method

# instance method works with the instance object of the class thi method can access and modify instance method. 
    class car:
    wheels=4
    
    def __init__(self,color):
        self.color=color 
        
    def show(self):
        print("helo")
        
        
# class method 
# we have to use decorator to use class method

class car:
    wheels=4
    
    def __init__(self,color):
        self.color=color 
        
    def show(self):
        print("helo")
        
    @classmethod
    def hello(cls):
        # cls target the calss location
        
        print("how are you")
        
        
# static Method

# it use simple decorator method 

@staticmethod
def static():
    print("hoe are you")
    
    #obj also call static method 