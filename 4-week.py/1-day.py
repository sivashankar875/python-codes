# Topic 1: if / elif / else
marks = 98
if marks>=95:
    print("A grade")
elif marks>=85:
    print("b grade")
elif marks>=75:
    print("c grade")
else :
    print("fail")

#Even or Odd
n=854544554141
if n % 2 == 0:
    print("even")
else:
    print("odd")
#Classify a Number
n=52551 
n=-55555
if n>=0:
    print("positive")
elif n<=0:
    print("negative")
else:
    print(zero)

#1 FizzBuzz
n=246810
if n % 15 ==0:
    print("fizzbuzz")
elif n % 3 == 0:
    print("fizz")
elif n % 5 == 0:
    print ("buzz")
else:
    print(n)
#Leap Year Checker
years=2024
if years % 4 ==0 and (years % 100 != 0 or years % 400 == 0):
    print("leap year")
else:
    print("not a leap year")

#Largest of Three Numbers without max(
a=5589555
b=5845879
c=3698745
if a>=b and a>=c:
    print("largest:",a)
elif b>=a and b>=c:
    print("largest:",b)
else:
    print("largest:",c)

#7 Vowel
ch = "b".lower()

if len(ch) != 1 or not ch.isalpha():
    print("Invalid input")
elif ch in {"a", "e", "i", "o", "u"}:
    print("Vowel")
else:
    print("Consonant")

#Example A: Simple matching + OR-pattern + Guard + Wildcard\\
day = "monday"
match day:
    case 'monday':
        print("start of the work week ")
    case "friday":
        print("weekend is near")
    case _:
        print("just a regular day")

day = "sunday"
match day:
    case "staurday" | "sunday":
        print("weekend!")
    case _:
        print("weekdays") 

status_code =520
match status_code:
    case 200:
        print("ok")
    case 300:
        print("redirect")
    case 500:
        print("f server error")
    case _:
        print("zero")

point = (0, 5)

match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"On the Y-axis at y = {y}")
    case (x, 0):
        print(f"On the X-axis at x = {x}")
    case (x, y):
        print(f"Point at ({x}, {y})")
    