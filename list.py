
print("It'll print from 0 to 10 decreasing 2 2 values")
l=list(range(0,10,2))
print(l)


print("To take the input from user")
list=eval(input())
print(list)
    
print("It'll print from 12 to 0 increasing 2 2 values")
l=list(range(12,0,-2))
print(l)
print(end="")


print("split")
s="virat plays for RCB"
l=s.split()
print(l)

print(end=" ")
l[0]="rahul"
print(l)
print(l[-1])

n=[1,2,3,4,5,6,7,8,9,10]
print(n[2:8:1])
print(n[10:1:-1])


print("Using while loop")
m=[0,1,2,3,4,5,6,7,8,9,10,]
i=0
while i<len(m):
    print(m[i])
    i=i+1


for m1 in m:
    print(m1)


print("to count the duplicates")
n=[1,1,12,1,12,14,14,45]
print(n.count(1))
print("to find index number")
print(n.index(1))
print("append used to insert the element at the ending")
n.append=("virat")
print(n)
print("insert will add into list within given index number here ex: indexis 1 and element is dhoni")
n.insert(1,"dhoni")
print(n)
n.insert(10,"rohit")
print(n)






o1=["virat","dhoni","rohit"]
o2=["starc","cummins","hazelwood"]
o1.extend(o2)
print(o1)
o1.extend("smith")
print(o1)
print("All duplicates will be removed")
o1.remove("hazelwood")
print(o1)





print("Pop")
n=[10,20,30,40,50]
print(n.pop())
print(n)
n.reverse()
print(n)
n.sort()
print(n)
o1.sort()
print(o1)





print("Cloning or aliyasing")
x=[10,20,30,40,50]
y=x[:]
print(y)


print("Copying")
x=[10,20,30,40,50]
y=x.copy()
print(y)




print("concatenate operator")
a=[10,20,30]
b=[40,50,60]
c=a+b
print(c)
[10, 20, 30, 40, 50, 60]



print("Repition operator")
y=x*3
print(y)
print("it'll print  3 times")

x=["virat","rohit","dhoni"]
y=["virat","rohit","dhoni"]
z=["Virat","Rohit","Dhoni"]
print("x ",x)
print("y ",y)
print("z",z)
print("x==y")

print(x==y)
print("x==z")
print(x==z)

print("tests wheter it is present or not")
n=[10,20,30]
print(10 in n)
print("to clear the lists")
n.clear()
print(n)
print("Lists within lists")
n=[14,87,[18,45]]
print(n[0])
print(n[2])
print(n[2][1])
print(n[2][0])


print("square of numbers")
s=[x*x for x in range(1,11)]
print(s)

v=[2**x for x in range(1,6)]
print(v)

m=[x for x in s if x%2==0]



words=["Virat","Dhoni","Rohit"]
i=[w[0] for w in words]
print(i)

