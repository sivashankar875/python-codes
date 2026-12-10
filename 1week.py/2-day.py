# 1.Print your name, age, and city on three separate lines.
print("name: siva")
print("age: 25")
print("city: hyderabad")

# 2.Print red, green, and blue separated by hyphens.
print("red" , "green", "blue" , sep="-")

# 3.Print Loading... and then done on the same line.
print("loading...", end="")
print("done")

# 4.Print the date 2024/01/15 using sep
print("2024", "01", "15", sep="/")

# 5.Print a two-line address using one print() call and \n
print("vit bhopal, kothiri kalan \nbhopal,madhya pradesh")

# 6.Print a name and score in aligned columns using \t
print("name \t score")
print("siva \t 100")

# 7.Print the Windows path C:\Users\Sam\Documents with literal backslashes
print("c:\\users\\sam\\documents")

# 8.Print: She said, "Hello!"
print('she said,"hello!"')

# 9.Using an f-string, print a sentence with a name and age, such as Maya is 22
name = "Maya"
age = 22
print(f"{name} is {age} years old.")

# 10 Print the same kind of sentence using comma-separated values.
name = "Maya"
age = 22
print(name, "is",age,"years old")

# 11.Print the same kind of sentence using + and str()
name= "siva"
age = 20
print(name  + "is" + str (age) + "years old")

# 12. Why does 'Age: ' + 25 fail? Fix it using str(), commas, and an f-string.
print('Age: ' + str(age))
print("Age:", age)
print(f"Age: {age}")

# 13.Print pi rounded to two decimal places.
pi = 3.14159
print(f"{pi:.3f}")

# 14.Print 1250000 with thousands separators.
n= 1250000
print(f"{n:,}")

# 15.Print 0.256 as a percentage with one decimal place.
n = 0.256
print(f"{n:.1%}")

# 16. Print two messages with a blank line between them.
print("nuvvu nanu emi cheyaleavu ra ")
print("nuvvu nanu emi pekuthavo peko")
print()
print("challa ne chusamule")

#17.What does this code print?
"""
print('a', 'b', sep='', end='!')
print('c')
"""
#output: ab!c

#18.Print a 3×3 box of stars using \n in one string.
print("***\n***\n***")