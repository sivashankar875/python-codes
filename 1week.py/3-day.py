# 1.Start at 0 and use += to reach 10 in two steps
x=0 # value is 0
x += 6 # value is now 6
"""
x = x + 6
x = 0 + 6
x = 6

"""
x += 4 
x = x+4
x = 6 + 4
x = 10

x=0
x +=6
x +=4
print(x) # value is 10

#Use -= to subtract from a score

score = 100
score -= 10
score = score - 10
score =100-10
score=90

score = 100
score -= 10
print(score)

# 3.Double a value with *=
x = 5
x *= 2                      # x=5
                            # x = x * 2
                            # x = 5 * 2
print(x) # value is 10

# 4.Build a string 'Python' using += from 'Py'
name = "ale"
name += "khya"
print(name)

# 5.Predict: x=10; x//=3; print(x)

x = 10
x //= 3
print(x) 

# 6 Predict: x=10; x%=4; print(x)
x= 10
x %= 4
print(x) 

# 7 Predict: x=2; x**=4; print(x)

x=2
x **= 4
print(x)

# 8 Rewrite count = count + 1 using +=
count = 5
count += 1
print(count)

# 9 Accumulate a running total of \(10, 20, 30\) by hand with +=
total = 0
total += 10
total += 20
total += 30
print(total)

# 10 Explain why x += 5 needs x to already exist
x = 100
x += 5
print(x) 

# 11 Assign 1, 2, 3 to x, y, z in one line
x, y, z = 1,2,3
print(z)
print(y)
print(x)

# 12 Assign the value 0 to three variables in one line

x =y=z=0
print(x)
print(y)
print(z)


#13 Swap two variables without a temp variable
x = 5
y = 10
x, y = y, x
print(x , y)

#14 Unpack a 2-element list into two variables
list1 = [15, 25]
a, b = list1
print(a)
print(b)    

# 15 Unpack a 3-item list of fruits into three names

siva = ["apple", "banana", "cherry"]
a, b, c = siva
print(b)
print(a)
print(c)  

# 16 Predict the error: a, b = 1, 2, 3
a, b ,c= 1, 2, 3
print(a)
print(b)
print(c)

#15 Assign name and age together from two values
name, age = "Alice", 30
print(name)
print(age)

#16 Print a single variable
x=siva
print(x)

#17 Print three variables comma-separated

a= 10
b= 20
c= 30
print(a, b, c)

# 18 Print a sentence mixing text and two variables via f-string
name = "siva"
marrired = "single"
print(f"my name is {name} and i am {marrired}") 

# 19 Join first and last name variables with +
frist_name ="avunu"
sceond_name = "kadhu"
full_name = frist_name +" "+ sceond_name
print(full_name)

# 20 Print 'Age: 25' by concatenating with str()
age = 25
print("Age: " + str(age ))  

# 21 Explain why 'Score: ' + 90 fails

marks= 90
print("score: " + str(90))

# 22 Build a full profile line from four variables using an f-string

student_name = "siva"
student_age = 20    
student_emailid ="siva105@gmail.com"
gender = "male"
student_phonemumber = 1234567890
student_address = "hyderabad"
student_branch = "cse"
course = "btech"
college_name = "vit"
print(f"my name is {student_name} i am  {student_age} old my email id is {student_emailid} and i am {gender} my phone number is {student_phonemumber} my address is {student_address} i am studying in {student_branch} branch and my course is {course} and my college name is {college_name}")    

#23 Compute area = length * width and print it in a sentence
length = 10
width = 5
area = length * width
print(f"the area of rectangle is {area} square units")

# 24 Swap three variables in a cycle (a→b→c→a)

name = "siva"
Name = "shankar"
names = "gudi"
name, Name, names = Name, names, name
print(name, Name, names)

# 25 Predict output of a chained assignment then reassignment
name = Name = names = "chatgpt"
name = "openai"
names= "gpt-4"
print(name, Name, names)