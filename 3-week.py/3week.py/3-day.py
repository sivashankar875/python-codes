#SETS
# 1.Creating a set
s={80,90,50,60,20}
print(s)
print(type(s))
#Removing duplicates
numbers = [80,60,70,50,80,50]
unique = set(numbers)
print(unique)
#adding element 
s={50,60,90}
s.add(8)
s.update([6,2])
print(s)
# removing elements 
s={90,70,50,6,40,1,2}
s.remove(1)
print(s)
s.discard(50)
print(s)
s.pop()
print(s)
x=s.pop()
print(x)
s.clear()
print(s)
#Union
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a|b)
print(a.union(b))

#Intersection
a = {1, 2, 3, 4}
b = {3,4, 5, 6}
print(a&b)
print(a .intersection(b))

#Difference
a = {1,5, 3, 4}
b = {3,8, 5, 6}
print(a-b)
print(a.difference(b))
print(b.difference(a))
print(b-a)

#Symmetric difference
a={1,2,3,4,}
b={3,4,6}
print(a^b)
print(b.symmetric_difference(a))

#Subset and superset
a = {1, 2}
b = {1, 2, 3, 4}
print(a.issubset(b))
print(b.issubset(a))
#Frozenset
s = frozenset([10, 20, 30,30,0,10])

print(s)
print(type(s))
#Set comprehension
squares={x*x for x in range(1,6)}
print(squares)
#Find duplicates using a set
numbers=[10,80,50,70,40,60,30,80,50,60,30]
seen = set()
for x in  numbers:
    if x in seen:
        print("duplicate:",x)
    else:
        seen.add(x)

