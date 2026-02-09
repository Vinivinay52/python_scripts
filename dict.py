d1={}
print(d1)

d1={"name":"vinay", "id":5441, "age":29}
print(d1)

print(d1["id"])

d1.update({"domain":["deveops","test","dev"]})
print(d1)
print(d1["domain"][2])

d1.update({"loc": {"workplace":"bangalore", "hometown":"shimoga"}})
print(d1["loc"]["hometown"])

print("key and values")
for k, v in d1.items():
    print(k, v)

print("*******key********")
for w in d1.keys():
    print(w)

print("*******value********")
for w in d1.values():
    print(w)

if "vinay" in d1:
    print("found")
else:
    print("not found")

d1.popitem()
print(d1)

d1.pop("id")
print(d1)

d2=d1
print(d2)


