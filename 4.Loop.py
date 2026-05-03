for i in range(1,6):
    print("Tiyasa")

for i in range(2,6,2):
    print(i)

for i in range(1,11):
    print("7 *", i, "=", 7*i)


n=2
while n <= 10:
    print(n)
    n += 3

N=1
while N<=10:
    print("7 *", N, "=", 7*N)
    N+=1

a=1
A=int(input("Enter a no. "))
while a <=10:
    print(A,"*",a," = ",A*a)
    a+=1


while True:
    no1=int(input("enter 1st no.: "))
    no2=int(input("enter 2nd no.:  "))
    print(no1+no2)
    repeat=input("want to stop (YES/NO)")
    if repeat == "YES":
        break


count=0
for i in range (1,501):
    if i%8==0 and i%12==0:
        print(i)
        count+=1
print(count)


x=1
while x<= 10:
     if x == 3:
         print("MyFav")
     else:
         print(x)
     x+=1


for i in range (1,11):
    if i == 5 or i == 7:
        continue
    else:
        print(i)

for i in range (1,6):
    if i == 4:
        break
    else:
        print(i)
print("Byeee")
