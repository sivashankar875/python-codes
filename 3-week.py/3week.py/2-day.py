# TUPLES
# 1: Creating a tuple
t = (10,20,50,60)
print(t)
print(type(t))
#Single-element tuple
t = (10,)
print(t)
print(type(t))
#Tuple indexing and slicing
t=(10,20,60,30,70)
print(t[0])
print(t[-1])
print(t[1:4])
#Tuple packing and unpacking
point = 50,60,80
x,y,z=point
print(x)
print(y)
print(z)
#Swapping two variables
a=50
b=58
a,b=b,a
print(a)
print(b)
#Tuple methods
t=(50,80,70,90,60)
print(t.count(70))
print(t.index(60))
print(len(t))
print(20 in t)
#Tuple as dictionary key
locations = {}
locations[(0,0)]="start"
locations[(2,3)]="end"
print(locations)
print(locations[(0,0)])
#Namedtuple
from collections import namedtuple
student = namedtuple("student",["name","score","branch"])
s = student("siva",85,"cse")
print(s.name)
print(s.score)
print(s.branch)
s1 = s._replace(score=95)
print(s1)

