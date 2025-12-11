"""age = int(input("Age: "))
if(age<13):
    print("child")
elif(age>=13 and age<20):
    print("Teenager")
else:
    print("Adult")"""

'''count = 0
while(count<5):
    print("Count: ", count+1)
    count+=1

#Reverse
count = 5
while(count>0):
    print("count:", count)
    count-=1

#Multiplication
num = int(input("Num: "))
count = 1
while(count<=10):
    print(f"{num} * {count} = {num*count}")
    count+=1

#Break
count = 1
while(count<=10):
    if(count==6):
        print("Break at: ", count)
        break

    count+=1

#Skip multiples of 3
count=1
while(count<=10):
    if(count%3==0):
        count+=1
        continue
    else:
        print(count)

    count+=1

#for
string = "Hello"
for var in string:
    if(var=='o'):
        print("Found")
    print(var)

string="hello"
if 'o' in string:
    print("Found")

#Range
for i in range(5):
    print(i)

#count number of i
word = "artificial intelligence"
count=0
for var in word:
    if(var=='a' or var=='e' or var=='i' or var=='o' or var=='u'):
        count+=1

print("Number of vowels:", count)

for i in range(1, 10, 2):
    print(i)

#sum of n natural numbers
num = int(input("num: "))
sum=0
for i in range(0, num+1):
    sum+=i
print("sum: ", sum)

#Functions
def say_hello():
    print("Hello Abhash")

say_hello()

def sum(a, b):
    print(a+b)

sum(1, 2)

a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

def avg(a, b, c):
    return (a+b+c)/3

print(avg(a, b, c))

#lambda
sum = lambda a, b: a+b
print(sum(2, 5))

#Factorial
val = 1
def fact(a, val):
    for i in range(1, a+1):
        val*=i
    print(val)

fact(5, val)

#Python Fundamentals solutions
#1
salary = int(input("Salry: "))
def tax_rate(salary):
    if(salary<30000):
        tax = (5*salary)/100
        print(tax)
    elif(30000<=salary<70000):
        tax = (15*salary)/100
        print(tax)
    else:
        tax = (25*salary)/100
        print(tax)

tax_rate(salary)

#2
a = int(input("a:" ))
b = int(input("b:" ))

def rang(a, b):
    for i in range(a, b+1):
        if(i%2==0):
            print(i)

rang(a, b)

#3
n = int(input("n: "))

def dig(n):
    while(n>0):
        print(n%10)
        n=int(n/10)

dig(n)

#4
n = int(input("n: "))
count=0
def no_dig(n, count):
    while(n>0):
        count+=1
        n=int(n/10)
    print(count)

no_dig(n, count)

#5
n = int(input("n: "))
sum=0

def sum_dig(n, sum):
    while(n>0):
        val = n%10
        sum+=val
        n=int(n/10)
    print(sum)

sum_dig(n, sum)

#6
for i in range(1, 101):
    if(i%3==0 and i%5==0):
        print(i)


#7
def work():
    val = input("val: ")
    while(val!="quit"):
        num = int(val)
        if(num>0):
            print("Postive")
        else:
            print("Negative")
        val = input("val: ")

work()'''

#9
n = int(input("N: "))
def prime(n):
    count=0
    if(n==1 or n==0):
        print("Not prime")
        return
    else:
        for i in range(2, n):
            if(n%i==0):
                count+=1
                break
    if count>=1:
        print("!prime")
    else:
        print("Prime")

prime(n)
