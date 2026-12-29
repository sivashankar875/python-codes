# LISTS
marks = [10,20,50,40]
print(marks)

student = ["siva",20,9.6,True]
print(student)

#creating list 
a=[1,2,3,5]
b=[]
c=list("siva")
d=list(range(2))
e = [5]*10
print(a,b,c,d,e)

#Why is this wrong for creating a 2D list?

siva = [[0]*3]*3
print(siva)
one = [[1]*3 for _ in range(2)]
print(one)

two = [[15]*2 for _ in range(5)]
print(two)

#3. CRUD Operations
# 1.create
a = ["siva","s","i","k","O"]
a.append('b')
print(a)

# 2. read 
a = ["siva","s","i","k","O"]
print(a[3])
print(a[-5])
print(a[2]) 

# 3.Update
a =[ 1,2,5]
a[2] = 55
print(a)

# 4. delete 
a = ['siva','one','two','three','foure']
a.remove('foure')
print(a)

a=[10,50,80,70]
a.append([100,2])
print(a)

a=[10,50,80,70]
a.extend ([100,90])
print(a)

#indexing and slicing

a = ["s","a","d","f","x","c"]
a=a[0:]
print(a)

a = ["s","a","d","f","x","c"]
a= a[-2]
print(a)

a = ["s","a","d","f","x","c"]
a= a[::-1]
print(a)

a = ["s","a","d","f","x","c"]
a= a[0:6]
print(a)

# sorting

num=[45,58,74,12,36]
num.sort()
print(num)
num.sort(reverse=True)
print(num)

#List Comprehension

num=[]
for x in range(5):
     num.append(x*x)
print(num)

a = [s+s for s in range(5)]
print(a)

#Move All Zeros to the End
nums= [10,20,80,0,100,5,2,7,00,55]
def move_zeros(nums):
     pos=0
print(nums)

nums =[10,50,80,0,60]
def move_zeros(nums):
     pos =0
     for x in nums:
          print(x)
move_zeros(nums)

name=["Siva","age",'Ph',"College"]
def move_uppercase(name):
     pos=([1])
     for x in name:
          print(x)
move_uppercase(name) 

nums = [10,0,50,70,55,99,0,22]
for x in nums:
     if x !=0:
          print(x)

nums=[20,20,30,0,2,200,54]
pos = 0
x = 0
nums[pos]=x
pos +=1
print(x)

nums = [10,50,8,60,30,40,20,4080,96,00,5,0,8,0]
pos=0
for x in nums:
     if x !=0:
          nums[pos]=x
          pos +=1
print(nums)

#Find the Second Largest Element

def second_largest(nums):
     first = float('-inf')
     second = float('-inf')
     for x in nums:
          if x>first:
               second = first
               first =x
          elif x > second and x !=first:
               second=x
     if second == float('-inf') :
          return None

     return second

nums = [10,20,30,55,60,3,2,100,500,54093]
print(second_largest(nums))


def second_largest(nums):
     first = float('-inf')
     second = float('-inf')
     for x in nums:
          if x>first:
               second=first
               first=x
          elif x > second and x !=first:
               second=x
     if second == float('-inf'):
          return None

     return second
          
nums = [5,15,25,35,45]
print(second_largest(nums))

