def wish(name):
    print("Hello",name,"Good Luck")

wish("Virat")
wish("Dhoni")


def cal(a,b):
    sum=a+b
    sub=a-b
    return sum,sub

t = cal(100, 18)

print("The results are")
print("Sum:", t[0])
print("Subtraction:", t[1])
