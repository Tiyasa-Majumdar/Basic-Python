country = ['Srilanka','Myanmar','India','China',         #index starts from 0
           'Russia','iran',12,98,5678,89.00,7.567,'China']
print(country)
print(type(country))

print(country[2])
print(country[-2])
print(country[-7])

print(country[1:5])
print(country[:2])
print(country[8:])
print(country[::2])
print(country[-6:-2])                    #print(country[-2:-5]) not possible
print(country[::-1])                     #Reverselist
print(country[-1:-5:-1])




for i in country:
    print(i)

for i in range (len(country)):
    print(country[i])

i=0
while i < len(country):
    print(country[i])
    i+=1

[print(i) for i in country]




print(len(country))

print(country.count("China"))

country.append("Mahabharat")
print(country)

country.insert(7,"Fuchka")
print(country)

country.remove(12)
print(country)

country.pop(4)
print(country)




name=[]
print(name)
name=country.copy()
print(name)

print(country.index("India"))

city=['kolkata','manali']
country.extend(city)
print(country)

country.reverse()
print(country)

ABC=[52,5,96,18,25,0,63]                    #not worked for alphanum list
ABC.sort()
print(ABC)

country.clear()
print(country)




l1=[30,50,40,20,70]
l2=[]
for i in l1:
    l2.append(i)
print(l1,"\n",l2)

l1=[30,50,40,20,70]
l2=[]
for i in l1:
    if i >= 50:
      l2.append(i)
print(l1,"\n",l2)

l3=[i for i in l1]                          #list comprehension method
print(l3)

l3=[i for i in l1 if i >= 50]               #list comprehension method
print(l3)