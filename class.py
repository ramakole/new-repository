

class student:
    '''This is Student class with required data'''
print(student.__doc__)
help(student)

print("NEXT EXAMPLE")


class student:
    rollno=491
    name="Jahnavi"
    def display(self):
        print("Rollno is ",self.rollno)
        print("Name is ",self.name)

        
                            

s1=student()           
s1.display()
s2=student()
'''s1 and s2 are objects'''
s2.rollno=490
s2.name="Gnana Sree"
s2.display()

print("NEXT EXAMPLE")





class student:
    def __init__(self):  
        self.rollno=None
        self.name =None

    def display(self):
        print("Rollno is", self.rollno)
        print("Name is", self.name)
s1 = student()
s1.rollno = 491
s1.name = "Jahnavi"
s1.display()


s2=student()
s2.rollno=490
s2.name="Gnana Sree"
s2.display()   
































