class dog:
    def sounds(self):
        return "Bow"
    
class cat:
    def sounds(self):
        return "Meow"

for animal in [dog(),cat()]:
    print(animal.sounds())
class dog:
    def __init__(self, name="Husky"):
        self.name = name
    
    def sounds(self):
        return f"{self.name} says Bow"
    
class cat:
    def __init__(self, name="Max"):
        self.name = name
    
    def sounds(self):
        return f"{self.name} says Meow"

for animal in [dog(), cat()]:
    print(animal.sounds())

a=dog()
print(a.sounds())
b=cat()
print(b.sounds())
