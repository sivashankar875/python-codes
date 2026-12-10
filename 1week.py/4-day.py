
# 1.Local and Global Scope

meassage = "hi siva" # global variable
def show():
    print (meassage)
show()

# 2.Fix a counter using global.

count= 1
def increment():
    global count
    count = count + 1
increment()
print(count)

# 3.Show a local variable is invisible outside its function.

def demo():
    name = "mike"
    print(name)
demo()
print()

# 4 . Why are parameters and returns better than globals

def add(a, b):
    return a + b

print(add(10, 20))

# 5. Create int, float and complex numbers.
a = 10
b = 3.14
c = 2 + 4j
print(type(a))
print(type(b))
print(type(c))

# 6. Show Python integers have no overflow
x = 2 ** 200
print(x)

# 7. Use underscores in large integers.
number = 100_200_100
print(number)

# 8.Predict arithmetic outputs.

print(7/2)
print(105//8)
print(7 % 2)
print(88 ** 9)

# 9.Why does 0.1 + 0.2 not equal 0.3?
print(0.1 + 0.2)

# 10.Check whether a number is even

n = 222
print(n % 1== 0) 

# 11.Get real and imaginary parts.
z = 2 + 3j
print(z.real)
print(z.imag)

# 12 Write a string containing an apostrophe in two ways.
a = "It's Python"
b = 'It\'s Python'

print(a)
print(b)

# 13 Write a three-line string.
text = """hello siva 
namaste to vit"""
print(text)

# 14 Get first and last characters.

a = "alekhya"
print(a[0])
print(a[-1])

# 15 Slice the first three characters.
a = "omnamasivaya"
print(a[0:1])

# 16 Find string length.

a="emi maya cheysave"
print(len(a))

# 17 Concatenate and repeat strings.
a = "nuvvu vastanu ante"
b = "nenu vadhu ani anatana"
print(a+ " " + b)
print(a*3 , b*3)

# 18Uppercase, lowercase and strip.
a = "nuvvu vastanu ante"
b = "nenu vadhu ani anatana"

print(a.upper(),b.upper())
print(a.lower(),b.lower())
print(a.strip())

#19.Split a string using commas.

a="one,two,three"
print(a.split(","))

s = "Python"

# s[2]="J"  # TypeError

s = "J" +s[2:]
print(s)

#20.Booleans and Truthiness
print(10 > 5)
print(10 == 10)
print(10 != 5)
print(10 <= 5)

#21 . Predict bool() outputs.
print(bool(0))
print(bool("hi"))
print(bool([]))
print(bool(None))

#22 .Average and f-string
score1 = 85
score2 = 90
score3 = 95

average = (score1 + score2 + score3) / 3

print(f"Average: {average:.2f}")
