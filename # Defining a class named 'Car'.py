# Defining a class named 'Car'
class Car:
    # Constructor to initialize attributes
    def __init__(self, make, model):
        self.make = make  # Instance attribute
        self.model = model  # Instance attribute

    # Method of the class
    def drive(self):
        print(f"The {self.make} {self.model} is driving.")

# Creating an object (instance) of the Car class
my_car = Car("Toyota", "Corolla")

# Calling the drive method using the object
my_car.drive()
