class student:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"Name: {name} , Age: {age} ")
        elif name:
            print(f"Name:{name}")
        else:
            print("No details: ")
s1=student()
s2=student("Virat")
s3=student("Smriti","18")


class student:
    def __init__(self,name=None,*age):
        if name and age:
            print(f"Name: {name}  Age: {age} ")
        elif name:
            print(f"Name:{name}")
        else:
            print("No details: ")
s1=student()
s2=student("Virat")
s3=student("Smriti","18")
s4=student("Kaur",18,19)
s5=student("Jemmimai",18,50)


