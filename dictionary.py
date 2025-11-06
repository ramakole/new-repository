d={}
print(d)
{}

print(type(d))
d={18:"Virat",17:"Rishab",1:"rahul"}
print(d)
{18: 'Virat', 17: 'Rishab', 1: 'rahul'}
print(d[18])
d[20]="axar patel"
print(d)
del d[20]
print(d)
len(d)
clear(d) #to clear everything in dictionary


print(d.get(100,"Guest")) #if there is element with key of 100 it'll return that particular element or else it'll return Guest
print(d.get(18,"Guest"))
print(d.popitem())

#to print the keys
print(d.keys)
for k in d.keys():
    print(k)




#to print the values
for v in d.values():
    print(v)

#to display the items
for k,v in d.items():
    print(k,v)

#it'll print if there is any key exist with 10 then it'll prints the element or else it'll add key with 10 and element is sachin
print(d.setdefault(10,"sachin"))

print(d)

