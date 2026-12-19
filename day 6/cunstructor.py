# constructor is a special method which is called when we create object of class
# constructor is used to initialize the attributes of class

# in normal function we use parameters to pass values
# but in class we use self to pass values and provide parmeter as well

class Factory:
    def__init__(self, material, zip,pockets):
        # self is location transfer
        #material, zip, pockets are parameters of class
        self.material = material
        self.zip = zip
        self.pockets = pockets
        
        def show(self):
            print(f"your obj are {self.material},{self.zip},{self.pocket}")
        
reebok=Factory("leather",3,2)
campus=Factory(nylon,3,3)
reebok.show