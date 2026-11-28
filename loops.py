a = [2,2,4,5,2,6,7]
b = {7,4,3,3,4,5,6,7,7,9,0}
for z in a:
    print(z)


for y in b:
    if y >= 7:
        print(y)


c = ["santhosh","kpavan","noll","dan dan narayana"]
d = {2,3,4,5,6,7,7,8,9,0,0}
e = ("goa",34,"yanam",45,"panducherry",38)

for x in c:
    print(x)
for w in d:
    print(w)
for u in e:
    print(u)

print(type(e))

for e in d:
    if e >= 5:
        print(e)



for values in range(8):
    print(values)

for values in range(9):
    count = 2

total = 1 + count
print("total sales:" , values)

day_sales =[2893,3484,4844,3893,3455]
total = 0
for allsales in day_sales:
    total = total + allsales
print(total)

if allsales >= 3500:
    allsales = total + 1
print(allsales)
