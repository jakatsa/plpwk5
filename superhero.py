# Parent Class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name}, protector of {self.city}!"

    def use_power(self):
        return f"{self.name} uses {self.power}!"

# Child Class (inherits from Superhero)
class FlyingHero(Superhero):
    def __init__(self, name, power, city, flying_speed):
        # Call the parent constructor
        super().__init__(name, power, city)
        self.flying_speed = flying_speed

    # Polymorphism: same method name, different behavior
    def use_power(self):
        return f"{self.name} soars at {self.flying_speed} km/h and unleashes {self.power}!"

# Another Child Class
class TechHero(Superhero):
    def __init__(self, name, power, city, gadgets):
        super().__init__(name, power, city)
        self.gadgets = gadgets

    def use_power(self):
        return f"{self.name} activates {len(self.gadgets)} gadgets to use {self.power}!"

# Example usage
hero1 = Superhero("Shadow Knight", "super strength", "Gotham")
hero2 = FlyingHero("Skyblade", "wind slash", "Metropolis", 500)
hero3 = TechHero("Iron Fist", "laser beams", "New York", ["Suit", "Drone", "AI Assistant"])

print(hero1.introduce())
print(hero1.use_power())

print(hero2.introduce())
print(hero2.use_power())

print(hero3.introduce())
print(hero3.use_power())
