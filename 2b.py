class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

class Dog(Animal):  # Inherits from Animal
    def bark(self):
        print(f"{self.name} is barking.")

class Cat(Animal):  # Inherits from Animal
    def meow(self):
        print(f"{self.name} is meowing.")
d = Dog("Buddy")
c = Cat("Whiskers")
d.eat()      # Inherited from Animal
d.bark()     # Dog's own method
c.eat()      # Inherited from Animal
c.meow()     # Cat's own method
