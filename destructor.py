import time
class test:
    def __init__(self):
        print("Object intialisation....")
    def __del__(self):
        print("Fullfilling last wish and performing clean up activities......")

t1=test()
t1=None
time.sleep(5)
print("End of application")
