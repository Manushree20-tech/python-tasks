-------------some of python problems worked during my 3-week wrkshp conducted by swpnoday program ------------

1.""" a="hello world"
print(a[3:5])
s="Exskilence"
count=0
for i in s:
    count+=1
if count%2==0:
    print(s[count//2-1])
else:
    print(s[count//2])
2.num=[10,20,30,40,50]
for i in range(len(num)//2):
    print(num[i]+num[-i-1])
s="python"
print(s[10])
print(s[-11])
print(10.9//2)
3.s="Exskilence"
count=0
for i in s:
    count+=1
if count%2==0:
    print(s[count//2-1])
else:
    print(s[count//2])
4.data=[1,'dinga',[10,20,[30,40]]]
print(data[2][2][1])
5.word='program'
v=""
print(word[-1]+word[1:-1]+word[0])
a,b=10,5
a,b=b,a
print(a,b)
6.a=[10,10.5,True,'hello']
for i in a:
    print(type(i))
print("1"+"1")
print(5//2)
7.a=[1,1.2,'Training',[1,2,3]]
for i in a:
    if type(i) in (int,float,bool):
        print(i,':'"single value",end=" ")
    else:
        print(i,':'"multi value", end="47 ")
8.a=[1,1.2,"Training",[1,2,3]]
print(type(a))
9.marks=int(input("enter marks"))
if marks<=35:
    print("fail")
else:
    print("pass")
10.num=int(input("enter the number"))
if num%2==1:
    print("weird")
    if n in range(2,5):
        print("not weird")
    elif range(6,20):
        print("weird")
    elif num>20:
        print("not werid")
    elif range(1,100):
        print("not weird")
    else:
        print("werid")
else:
    print("invaild")

11.python_marks = int(input("Enter Python marks: "))
ml_marks = int(input("Enter ML marks: "))
ai_marks = int(input("Enter AI marks: "))
nlp_marks = int(input("Enter NLP marks: "))
if python_marks < 35:
    print("Fail in Python")
elif ml_marks < 35:
    print("Fail in ML")
elif ai_marks < 35:
    print("Fail in AI")
elif nlp_marks < 35:
    print("Failed in NLP")
else:
    total = python_marks + ml_marks + ai_marks + nlp_marks
    if total > 200:
        print("Pass")
        print("Total Marks:", total)
    else:
        print("Fail")
12.a = [1, 1.2, True, "Training", [1, 2, 3]]
x = []
y = {}
z = {}
for i in range(len(a)):
    value = a[i]
    if type(value) == int:
        datatype = "int"
    elif type(value) == float:
        datatype = "float"
    elif type(value) == bool:
        datatype = "boolean"
    elif type(value) == str:
        datatype = "string"
    elif type(value) == list:
        datatype = "list"
    x.append(datatype)
    if type(value) in [int, float, bool]:
        category = "Single value"
    else:
        category = "multi value"

    y[i + 1] = category
    z[i + 1] = [category, datatype]

print("Output-1 :", x)
print("Output-2 :", y)
print("Output-3 :", z)
s=input("enter str")
13.if s==s[::-1]:
    print("palindrome")
else:
    print("NP")
14.n=int(input("enter number:"))
fact=1
for i in range(1,n+1):
    fact*=i
print("fact of num",fact)
15.n=int(input("enter number:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b
16.t=[9,8,7,5,4,3,7,3,6,7,1,2,4]
new=t.copy()
print(t.pop())
print(t)
print(new)
17.L=[10,20,30,40,50]
L.append(22)
print(L)
18.m=[10,33,57,89,34]
m.pop(3)
print(m)
19.k=[23,12,45,67,86]
k.remove(45)
print(k)
20.t=(1,2,3,4,5,6,7,3,3,3,1,1)
print(type(t))
print(t.count(1))
a=9
b=6
a is b
s=9
m=9
s is m
21.l="python programming"
print("py" in l)
"java" in l
22.a=[1,2,3]
b=[3,2,1]
print(a==b)
23.m="manu"
l="manu"
print(m==l)
24.a=int(input("enter number:"))
b=int(input("enter number:"))
c=int(input("enter number:"))
d=int(input("enter number:"))
if a>b and a>c and a>d:
    print("a is largest",a)
elif  b>c and b>d:
    print("b is largest",b)
elif c>d:
    print("c is largest",c)
else:
    print("d is largest",d)
num=5
num*=3
print(num)
25.a=[10,45,23,17]
print(max(a))
26.a=[1,2,3,4,5,6]
sum=0
for i in a:
    if i%2==0:
        sum+=i
print(sum)
27.for i in range(2,11):
    if i%2==0:
        print(i)
28.m="python"
i=0
while i<len(m):
    if i%2==0:
        print(m[i])
    i+=1        
29.m="python"
for i in range(len(m)):
    if i%2==0:
        print(m[i])
    
30.a="abc123@gmail.com"
i=0
b=''
c=''
d=''
while i<len(a):
    ch=a[i]
    if ("A"<=ch<="z") or ("a"<=ch<="z"):
        b=b+ch
    elif ("0"<=ch<="9"):
        c=c+ch
    else:
        d=d+ch
    i+=1
print(b)
print(c)
print(d)
31.a="abc123@gmail.com"
b=''
c=''
d=''
for i in range(len(a)):
    ch=a[i]
    if ("A"<=ch<="z") or ("a"<=ch<="z"):
        b=b+ch
    elif ("0"<=ch<="9"):
        c=c+ch
    else:
        d=d+ch
print(b)
print(c)
print(d)
###  Print uppercase letters of given string without using the inbuilt upper(function)
a='PyTHonABc'
i=0
while i<len(a):
    ch=a[i]
    if ('A'<=ch<='Z'):
        print(a[i])
    i+=1    
###  Print uppercase letters of given string without using the inbuilt upper(function)
a='PyTHonABc'
for i in range(len(a)):
    ch=a[i]
    if ('A'<=ch<='Z'):
        print(a[i])
     
###  Write a program to check whether the given number is a prime or not.
num=int(input("enter number"))
if num%2==0:
    print('even')
else:
    print('odd')
### Character count dictionary from string
a='banana'
i=0
c={}
while i<len(a):
    
#### Extract and print characters from the string that are at odd indices
a='python'
for i in range(len(a)):
    if i%2==1:
        print(a[i])
    
### Factorial of a number
n=int(input('enter number'))
r=0
fact=1
for i in range(1,n+1):
    fact*=i
    r+=fact
print(fact)
print(r)
y={}
ab="banana"
for i in ab:
    if i in y:
        y[i]+=1
    else:
        y[i]=1
print(y)
y={}
a="banana"
for i in a:
    y[i]=y.get(i,0)+1
print(y)
# 9. Reverse a string, do not use the slicing method
s = input("Enter a string: ")
rev = ""
for i in s:
    rev = i + rev
print(rev)
# 10. Factorial of a number
# Input: 5
# Output: 120
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)
# 11. Extract and print characters from the string that are at odd indices
# Input: Python
# Output"
# y
# h
# n
s = input("Enter a string: ")
for i in range(len(s)):
    if i % 2 != 0:
        print(s[i])
# 12. Program to convert given uppercase string to lowercase string without inbuilt function.
# Input: HELLO
# Output: hello
s = input("Enter uppercase string: ")
result = ""
for ch in s:
    if 'A' <= ch <= 'Z':
        result += chr(ord(ch) + 32)
    else:
        result += ch

print(result)
# 13. Print the count of lowercase vowels in the string 'Krishanan Ronaldoo'(He is an indian)
# Input: Krishanan Ronaldoo
# Output: 7
s = "Krishanan Ronaldoo"
count = 0
for ch in s:
    if ch in "aeiou":
        count += 1
print(count)
# 14. String compression (Run-length encoding style)
# Input: aabbccc
# Output: a2b2c3
s = input("Enter a string: ")
result = ""
count = 1
for i in range(len(s) - 1):
    if s[i] == s[i + 1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1
result += s[-1] + str(count)
print(result)
# 15. Palindrome check using for-loop reverse logic, do not use the slicing.
# Input: madam
# Output:Palindrome
s = input("Enter a string: ")
rev = ""
for ch in s:
    rev = ch + rev
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
# 16. Return list of values starting from next of middle element if middle exists, if not print “collection dont have middle element”
# Input: [10,20,30,40,50]
# Output: [40,50]

# Input: [10,20,30,40]
# Output: collection dont have middle element

lst = eval(input("Enter list: "))
if len(lst) % 2 != 0:
    mid = len(lst) // 2
    print(lst[mid + 1:])
else:
    print("collection dont have middle element")
# 17. Armstrong number program
# Input: 153
# Output: Armstrong Number
n = int(input("Enter a number: "))
temp = n
power = len(str(n))
sum1 = 0
while temp > 0:
    digit = temp % 10
    sum1 += digit ** power
    temp //= 10
if sum1 == n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
# 19. Print first 8 fibonacci numbers
# Input: No Input
# Output
# 0
# 1
# 1
# 2
# 3
# 5
# 8
# 13

a = 0
b = 1
for i in range(8):
    print(a)
    a, b = b, a + b
# 18. Print the second largest element in the list.
# Input: [10,25,40,15,30]
# Output: 30
lst = [10, 25, 40, 15, 30]
largest = second = float('-inf')
for num in lst:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num
print(second)
# 22. Print all characters in the given string but Skip vowels in that string(use continue keyword).
# Input
# python

# Output
# p
# y
# t
# h
# n

s = input("Enter a string: ")
for ch in s:
    if ch.lower() in "aeiou":
        continue
    print(ch)
# 23. Find the string elements, convert into integer and sum it.
# Input: d = ['7', 2, 3, '1']
# Output: 13

d = ['7', 2, 3, '1']
sum = 0
for i in d:
    sum += int(i)

print(sum)
# 24. Print the unique characters with its count in dictionary.
# Input: D = "MALAYALAM"
# Output: {'M': 2, 'A': 4, 'L': 2, 'Y': 1}
D = "MALAYALAM"
result = {}
for ch in D:
    result[ch] = D.count(ch)
print(result)
# 24. Print the unique characters with its count in dictionary.
# Input: D = "MALAYALAM"
# Output: {'M': 2, 'A': 4, 'L': 2, 'Y': 1}
D = "MALAYALAM"
result = {}
for i in D:
    result[i] = result.get(i,0)+1
print(result)
# 25. Functions without args and without return
# a) Write a function to find the length of string
# Input: Python
# Output: 6
def find_length():
    s = input("Enter a string: ")
    count = 0
    for i in s:
        count += 1
    print(count)
find_length()
# b) Write a function to Extract odd index special characters from the string.
# Input: ab@#12$%
# Output
# #
# %
def odd_special():
    s = input("Enter a string: ")
    for i in range(len(s)):
        if i % 2 != 0 and not s[i].isalnum():
            print(s[i])
odd_special()
# b) Write a function to Extract odd index special characters from the string.
# Input: ab@#12$%
# Output
# #
# %
def odd_special():
    s = input("Enter a string: ")
    for i in range(len(s)):
        if i % 2 != 0 and s[i] in "!@#$%&^~*  ":
            print(s[i])
odd_special()
# 26. Function with arguments and without return type
# a) Convert all uppercase alphabets in a given string into lowercase
# Input: PyTHon
# Output: python
def to_lower(s):
    result = ""
    for ch in s:
        if 'A' <= ch <= 'Z':
            result += chr(ord(ch) + 32)
        else:
            result += ch
    print(result)
to_lower("PyTHon")
97+32
print(ord("A"))
print(ord('a'))
# b) Lower-to-Upper conversion function
# Input: python
# Output: PYTHON
def to_upper(s):
    result = ""
    for ch in s:
        if 'a' <= ch <= 'z':
            result += chr(ord(ch) - 32)
        else:
            result += ch
    print(result)
to_upper("python")
# 27. Function without args and with return
# a) Write a program to find the area of a circle
# Input: Radius = 7
# Output: 153.94
# Using: 3.14 × 7 × 7

def area_circle():
    r = 7
    area = 3.14 * r * r
    return area

print(area_circle())
# b) Factorial sum program
# Input: 5
# Output: 153
# Explanation:
# 1! + 2! + 3! + 4! + 5!
# = 1 + 2 + 6 + 24 + 120
# = 153
def factorial_sum():
    n = 5
    total = 0
    fact = 1
    for i in range(1, n + 1):
        fact *= i
        total += fact
    return total
print(factorial_sum())
# 28. Function with arguments and return type
# a) Write a program to design a basic calculator which performs add,sub,mut, div using typeof
# Input: calc(2, 2, '+')
# Output: 4

# Input: calc(10, 5, '-')
# Output: 5

# Input: calc(4, 5, '*')
# Output:20

# Input: calc(20, 4, '/')
# Output:5.0

def calc(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b
    else:
        return "Invalid Operator"
print(calc(2, 2, '+'))
print(calc(10, 5, '-'))
print(calc(4, 5, '*'))
print(calc(20, 4, '^'))
def calc(a, b, op):
    match op:
        case '+':
            return a + b
        case '-':
            return a - b
        case '*':
            return a * b
        case '/':
            return a / b
        case _:
            return "Invalid Operator"

print(calc(2, 2, '+'))   
print(calc(10, 5, '-'))  
print(calc(4, 5, '*'))    
print(calc(20, 4, '/'))   
# 21. Write a program to keep asking the user correct password until the entered password is 
# correct.
# Input
# 1234
# abcd
# admin123

# Output
# Incorrect Password
# Incorrect Password
# Login Successful

correct_password = "admin123"
while True:
    password = input("Enter password: ")

    if password == correct_password:
        print("Login Successful")
        break
    else:
        print("Incorrect Password")


###--------------------------------some other problems--------------------------
1.for i in range(5):
    print("*" *5)
2.l=6;b=3
for i in range(3):
    print("*" *6)
3.n=5
for i in range(1,n+1):
    print("*" * i)
4.n=5
for i in range(5,0,-1):
    print("*" *i)
5.n=5
for i in range(1,n+1):
    print('' * (n-i) + "*" *i + ''+ (n-i))
6.n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*i)
7.n=5
for i in range(5,0,-1):
    print(" " *(n-i)+"*"*i)
8.n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
9.n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))
10.n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
for i in range(n-1,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))
    
11.n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
for i in range(n-1,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))
12.n=5
for i in range(1,n+1):
    print("*" * i)
for i in range(n-1,0,-1):
    print("*" *i)

13.def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(8))
## 1. Count occurrences of a character in a string using recursion Program python
def count_char(s, ch):
    # Base case
    if len(s) == 0:
        return 0

    # Recursive case
    if s[0] == ch:
        return 1 + count_char(s[1:], ch)
    else:
        return count_char(s[1:], ch)


s = input("Enter a string: ")
ch = input("Enter a character: ")

print("Number of occurrences:", count_char(s, ch))
## 2. Binary Search using Recursion Program python
def binary_search(arr, target, low, high):
    # Base case
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


arr = [10, 20, 30, 40, 50, 60]
target = int(input("Enter target element: "))

result = binary_search(arr, target, 0, len(arr) - 1)

print("Index:", result)
## 3. Josephus Problem using Recursion Program python
def josephus(n, k):
    # Base case
    if n == 1:
        return 0

    # Recursive case
    return (josephus(n - 1, k) + k) % n


n = int(input("Enter number of people: "))
k = int(input("Enter k value: "))

survivor = josephus(n, k) + 1

print("Position of survivor:", survivor)
def print_n(i,n):
    print(i)
    if i==n:
        return
    print_n(i+1,n)
n=10
print_n(1,n)
def print_n(n):
    if n ==0:
        return 
    print(n)
    print_n(n-1)
n=10

print_n(n)
def fact_n(n):
    if n<=1:
        return 1
    fact=1
    if fact(n-1)+fact(n-2):
        return fact(n)
n=5
print(fact_n(n))
def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive case
    return n * factorial(n - 1)


num = int(input("Enter a number: "))
print("Factorial =", factorial(num))
a=[1,2,3,1,0,2,2,0,3,4]
b=[]
for i in range(len(a)):
    for j in range(len(a)):
        if a[i]==a[j] and a[i] not in b:
            b+=[a[i]]
b.sort()
print(b)
x=[18,2,1,4,3,2,3,5,2]
y=[16,5,4,3,2,2,2,1,5,6,7]
z=[]
for i in x:
    for j in y:
        if i==j and i not in z:
            z+=[i]
z.sort()
print(z)
#### not right
x=list(input())
y=list(input())
z=[]
for i in x:
    for j in y:
        if i==j and i not in z:
            z+=i
z.sort()
print(z)
def sum_n(n):
    if n==0:
        return 0
    return n +sum_n(n-1)
print(sum_n(2))

def num(n):
    if n==0:
        return
    print(n)
    num(n-1)
    print(n)
num(3)
    
def fibo_num(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    return fibo_num(n-1)+fibo_num(n-2)
fibo_num(7)
def triangle(i,n):
    if i==n+1:
        return 0
    print("*" * i)
    triangle(i+1,n)
n=5
triangle(1,n)
def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)
print(fact(5))
def even_n(i,n):
    if i==n+2:
        return 
    print(i)
    even_n(i+2,n)
even_n(2,20)
n = int(input())

for _ in range(n):
    num = input().strip()
    if len(num) == 10 and num.isdigit() and num[0] in "789":
        print("YES")
    else:
        print("NO")
n = int(input())

for _ in range(n):
    num = input().strip()
11
    if len(num) == 10 and num.isdigit() and num[0] in "789":
        print("YES")
    else:
        print("NO")
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid
            elif target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1

        return -1

arr = [10, 20, 30, 40, 50, 60]
target = input("Enter target element: ")

        
def fun(lst, i):
    if i == len(lst):
        return
    print(lst[i])
    fun(lst, i + 1)
    print(lst[i])
fun(['q', 'a', 'c','m','k'], 0)


 """
