#1
population = 1_400_000_000
print(population)
#2
b = 0b1010
o = 0o17
h = 0xFF
print(b)
print(o)
print(h)
#3
num = 25
print(bin(num))
print(oct(num))
print(hex(num))
#4
print(round(7.8))
print(round(4.5))
print(round(6.5))
#5
print(abs(-15))
print(abs(-25.5))
print(abs(0))
#6
num = 3.141592
print(round(num, 2))
#7
num = 1456
print(round(num, -2))
#8
a = 29
b = 6
result = divmod(a, b)
print(result)
#9
numbers = [10, 20, 30, 40, 50]
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))
#10
a = 0.1 + 0.2
print(a)
print(a == 0.3)
print(abs(a - 0.3) < 1e-9)
#11
print(pow(2, 10))
print(pow(5, 3))
print(pow(3, 4))
#12
print(round(2.5))
print(round(3.5))
print(round(4.5))
print(round(5.5))
#13
a = 20
b = 10
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
#14
numbers = [12, 25, 8, 40, 15, 30, 5, 50]
print("Sum:", sum(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
#15
print(int(-7.9))
print(-7.9 // 1)
#16
num = 25
result = float(num)
print(result)
print(type(result))
#17
num = "100"
result = int(num)
print(result)
print(type(result))
#18
a = str(100)
b = str(25.5)
c = str(True)
d = str([10, 20, 30])
print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
#19
age = input("Enter your age: ")
age = int(age)
print("Your age is:", age)
print(type(age))