# Assignment 1: Design Your Own Class

# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}...")
    
    def info(self):
        print(f"{self.brand} {self.model} with {self.storage}GB storage")


# Inherited class
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, storage, stylus):
        # call the base class constructor
        super().__init__(brand, model, storage)
        self.stylus = stylus
    
    def draw(self):
        if self.stylus:
            print("Drawing with the stylus.")
        else:
            print("This model has no stylus.")



# Assignment 2: Polymorphism Challenge

class Car:
    def move(self):
        print("Driving on the road...")

class Plane:
    def move(self):
        print("Flying in the sky...")

class Boat:
    def move(self):
        print("Sailing on the sea...")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
