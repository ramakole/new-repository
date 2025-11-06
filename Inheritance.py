class animal:
    def sound(self):
        print("Animal Sound")
class dog(animal):
    def bark(self):
        print("Bark")
d=dog()
d.bark()
d.sound()
                                                                                   

print("Multilevel Inheritance")
print()
class a:
    def player18(self):
        print("Player 18",end=":")
        print("Virat Kohli")
class b(a):
    def player7(self):
        print("Player 7",end=":")
        print("Dhoni")
class c(b):
    def player45(self):
        print("Player 45",end=":")
        print("Rohit Sharma")

s=c()
s.player18()
s.player7()
s.player45()

print("Multiple Inheritance")
class a:
    def step_1(Self):
        print("step1")
class b:
    def step_2(Self):
        print("step2")
class c(a,b):
    pass

s=c()
s.step_1()
s.step_2()

print("Hierarchial Inheritance")
class parent:
    def show(self):
        print("Parent")
class child1:




class a:
    def methoda(self):
        print("A")
    
