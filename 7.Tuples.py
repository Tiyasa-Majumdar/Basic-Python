a = 'apple','mango','banana',1,67,1.23
b = ('apple','mango','banana',1,67,1.23)
print(a,b)
print(type(a))

#mutable        (no add, no remove, no edit)

c='ironman'
d=('ironman')
c1='ironman',
d1=('ironman',)
print(type(c),type(c1),type(d),type(d1))

print(a[1:3])
print(a[:3])
print(a[2:])
print(a[::2])
print(a[1::2])
print(a[::-1])
print(a[2::-1])

for i in a:
    print(i)

for i in range(len(a)):
    print(a[i])

i=0
while i < len(a):
    print(a[i])
    i+=1

a=list(a)
print(type(a))

a=tuple(a)
print(type(a))

print(a.count(1))

print(a.index('banana'))

