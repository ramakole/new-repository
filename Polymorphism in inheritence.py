class animal:
    def speak(self):
        return "Some sound"
class dog(animal):
    def speak(self):
        return "Woof!"
class cat(animal):
    def speak(self):
        return "Meow!"
a1=[animal  (),dog(),cat()]
for a in a1:
    print(a.speak())
