#
# Activity 2: Polymorphism Challenge! 🎭
#
# This program demonstrates polymorphism using a base Vehicle class
# and several subclasses (Car, Plane, and Boat) with a shared 'move()' method.
#

# The base class, or parent class.
# It defines a common interface that all child classes will inherit.
class Vehicle:
    """A generic class to represent a vehicle."""
    
    def __init__(self, name):
        self.name = name

    def move(self):
        """
        A generic method for a vehicle to move.
        This is a placeholder that will be overridden by child classes.
        """
        print(f"{self.name} is moving.")

# A subclass that inherits from the Vehicle class.
class Car(Vehicle):
    """A specific class for a car."""
    
    # Method overriding: The 'move' method is redefined here to provide
    # car-specific behavior. This is a key aspect of polymorphism.
    def move(self):
        print(f"The {self.name} is driving. ")

# Another subclass that inherits from Vehicle.
class Plane(Vehicle):
    """A specific class for a plane."""
    
    # Method overriding for a plane's specific behavior.
    def move(self):
        print(f"The {self.name} is flying. ")

# Another subclass for a boat.
class Boat(Vehicle):
    """A specific class for a boat."""
    
    # Method overriding for a boat's specific behavior.
    def move(self):
        print(f"The {self.name} is sailing. ")

# --- Demonstration of Polymorphism ---

# Create a list of different vehicle objects.
# Even though they are different types (Car, Plane, Boat), they all
# share the same 'move' method interface.
vehicles = [
    Car("Ford Mustang"),
    Plane("Boeing 747"),
    Boat("Sailboat")
]

# Iterate through the list and call the 'move' method on each object.
# The program automatically knows which 'move' method to call based on
# the object's class at runtime. This is polymorphism in action!
print("--- Starting the Polymorphism Demo ---")
for vehicle in vehicles:
    vehicle.move()

print("-" * 35)
