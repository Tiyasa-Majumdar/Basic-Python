employee = {"name":"john","age":24,"gender":"male"}

print(employee)
print(employee["age"])



for i in employee:
    print(i)

for i in employee:
    print(employee[i])

for i in employee.values():
    print(i)

for i,j in employee.items():
    print(i,"-",j)



print(employee.get("name"))

print(employee.items())

print(employee.keys())

print(employee.values())

a = employee.copy()
print(a)




print(employee.setdefault("age",22))

employee.update({"name":"Tiyasa","city":"kolkata"})
print(employee)

employee.pop("gender")
print(employee)

employee.popitem()
print(employee)

employee.clear()
print(employee)




emp={1:{"name":"Riya","age":21,"gender":"female"},
     2:{"name":"Ron","age":23,"gender":"male"},
     3:{"name":"piya","age":22,"gender":"female"}}

print(emp)

print(emp[1])

print(emp[2]["age"])