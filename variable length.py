
class calculator:
    def add(self,*args):
        return sum(args)
c=calculator()
print(c.add(2))
print(c.add(10,8))
print(c.add(40,5))
