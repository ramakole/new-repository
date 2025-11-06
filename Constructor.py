class test:
    def __init__(self):
        print("Constructor Execution")
    def m1(self):   #method(m1)
        print("Method Execution")
t1=test()  #object creation (here it is t1)
t2=test()
t2.m1()
t3=test()
t1.m1()



class student:
    def __init__(self,x,y,z):
        self.name=x
        self.rollno=y
        self.marks=z
    def display(self):
        print(f"Student name : {self.name} \n Rollno.:{self.rollno} \n Marks:{self.marks}")
s1=student("Virat",18,80)
s1.display()
s2=student("ABD",17,75)
s2.display()
