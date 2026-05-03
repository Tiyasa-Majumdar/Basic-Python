a = {"hulu","bulu","pulu","tulu","lulu"}

print(a)
print(type(a))



for i in a:
    print(i)



a.add("kulu")
print(a)

a.pop()
print(a)

a.remove("bulu")                     #for existing val same as remove
print(a)
#a.remove("tuktuk")                   #for missing val giving error
#print(a)

a.discard("lulu")                    #for existing val same as remove
print(a)
a.discard("tuktuk")                 #for missing val remain silent
print(a)

b=a.copy()
print(b)




x={"ironman","hulk","thor","captain america"}
y={"superman","batman","wonder-woman"}
z={"hulk","thor"}

print(x.isdisjoint(y))              #giving true if 2 sets is totally diff
print(x.isdisjoint(z))

print(y.issubset(y))
print(z.issubset(x))
print(x.issubset(z))

print(x.issuperset(z))
print(z.issuperset(x))
print(x.issuperset(y))

w={"hulk","thor","spiderman"}
x.update(w)
print(x)

a.clear()
print(a)




print(x.union(w))

print(x.difference(w))

x.difference_update(w)           #direct update set x with the result
print(x)

print(z.intersection(w))

w.intersection_update(z)
print(w)

s={"batman","deadpool","black_panther"}
print(s.symmetric_difference(y))

s.symmetric_difference_update(y)
print(s)