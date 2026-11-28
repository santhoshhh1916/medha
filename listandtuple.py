cities_visited = ['Hyderabad','vijayawada','kerala','pune']
cities_visited.append('leh')
print(cities_visited)
cities_visited.remove('vijayawada')
print(cities_visited)
cities_visited.insert(1,'ladak')
print(cities_visited)


print(cities_visited[0:3])
print(cities_visited[-4:-2])

cities_needed_visit = ('danushkoti','goa','gokarna','rushikesh','goa','usa','thailand','usa')

print(cities_needed_visit)
print(cities_needed_visit[3])
print(cities_needed_visit.index('usa'))

set_ex = {'danushkoti','goa','gokarna','rushikesh','goa','usa','thailand','usa'}

print(set_ex)
print(sorted(set_ex))
set_ex.add('bangkok')
print(set_ex)
set_ex.remove('gokarna')
print(set_ex)
print(len(set_ex))


student = {
    "Name" : "SANTHOSH",
    "Place": "Vijayawada",
    "Age"  : 23,
}
print(student)
students = {
    "names":["noel","pavan","narayana"],
    "from": ("lotus","singhnagar","colony"),
    "age":{23,24,25}
}
print(students)

print(type(students['from']))