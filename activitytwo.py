# Base Class
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


# Child Classes
class Car(Vehicle):
    def move(self):
        return f"{self.name} is Driving "


class Plane(Vehicle):
    def move(self):
        return f"{self.name} is Flying"


class Boat(Vehicle):
    def move(self):
        return f"{self.name} is Sailing "


class Bike(Vehicle):
    def move(self):
        return f"{self.name} is Cycling "


# Example usage
vehicles = [
    Car("Tesla"),
    Plane("Boeing 747"),
    Boat("Pirate Ship"),
    Bike("Mountain Bike"),
]

for v in vehicles:
    print(v.move())
 