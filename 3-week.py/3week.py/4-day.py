#DICTIONARIES
#Creating a dictionary
student={
    "name":"siva",
    "age":21,
    "branch":"cse"
}
print(student)
#Accessing dictionary values
student = {
    "name": "Siva",
    "age": 20,
    "branch": "CSE"
}

print(student.get("name"))
print(student.get("age"))
#Adding and updating values
student = {
    "name": "Siva",
    "age": 20
}
student["branch"]="cse"
student["age"]=21
print(student)
#Removing dictionary items
student = {
    "name": "Siva",
    "age": 20,
    "branch": "CSE"
}
del student["age"]
print(student)
x=student.pop("branch")
print(x)
print(student)
#Dictionary methods
student = {
    "name": "Siva",
    "age": 20,
    "branch": "CSE"
}
print(student.keys())
print(student.values())
print(student.items())
#Using update()
a ={"name":"siva","age":20}
a.update({"age":31,"branch":"cse"})
print(a)
#Using setdefault()
student = {"name": "Siva"}

student.setdefault("age", 20)

print(student)
#Dictionary from two lists
keys = ["name", "age", "branch"]
values = ["Siva", 20, "CSE"]

student = dict(zip(keys, values))

print(student)
#Nested dictionary
student={
    "siva":{
        "math":90,
        "python":90
    },
    "ravi":{
        "math":40,
        "python":88
    },
}
print(student["siva"]["python"])
student["ravi"]["math"]=90
print(student)
#defaultdict
from collections import defaultdict

students = defaultdict(list)

students["CSE"].append("Siva")
students["CSE"].append("Ravi")
students["ECE"].append("Arun")

print(dict(students))
#Merge two dictionaries
a = {"x": 10, "y": 20}
b = {"y": 30, "z": 40}

merged = {**a, **b}
print(merged)