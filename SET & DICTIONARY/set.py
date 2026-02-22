A = set()                           #Dont use s = {} as it will create an empty dictionary
s={1,22,3,4,3,4,5,76,88,2,}

l=list(s)
l.sort()
print(l)

a=s.copy()
a.add("ashish")
print(a)

print(len(s))

s.clear()
print(s)