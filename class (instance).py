class student:
    def __init__(self,name,roll):
        #instance variables created inside constructor using self
        self.name=name
        self.roll=roll
        print("Inside Constructor ")
        print("Name ",self.name)
        print("Roll number : ",self.roll)

    def update_marks(self,marks):
        #instance variable created/modified inside instance method using self
        self.marks=marks
        print("Inside Instance method : ")
        print(f"{self.name}'s Marks updated to: ",self.marks)
#accessing and modifiyng instance variables from outside the class using object reference
s1=student("Virat",18)
print("Outside of class : ")
print("Name(before): ",s1.name)
#modifying instance variable
s1.name="Virat Kohli"
print("Name (after): ",s1.name)
#calling instance method to add/update marks
s1.update_marks(85)
#accessing newly added instance variable(marks) from outside
print("Marks (outside): ",s1.marks)























































































