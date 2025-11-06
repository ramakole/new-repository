class Student:
    __rollno = 105       # private class variable
    __name = 'Hasini'    # private class variable

    def __display(self):  # private method
        print("Roll no. is", Student.__rollno)
        print("Name is", Student.__name)

    def show(self):       # public method that calls private method
        self.__display()

s1 = Student()
s1.show()

class student:
    __rollno=105
    __name='hasini'
    
    def display(self):
        print("Roll no. is ",__self.rollno)
        print("Name is ",__self.name)
s1=student()
s1.display()



class student:
    __rollno=105
    __name='hasini'
    
    def display(self):
        print("Roll no. is ",self.rollno)
        print("Name is ",self.name)   #it'll not print value because name is diclared as private variable (using __)
s1=student()
s1.display()

