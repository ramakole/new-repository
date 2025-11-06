

class demo:
    def greet(self,name=None):
        if name:
            print(f"Hello,{name}!")
        else:
            print("Hello")

obj=demo()
obj.greet()
obj.greet("Virat","Kohli")
