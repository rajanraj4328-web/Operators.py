# Arithmetic operatores
# addition
a = 20
b = 40
print(a+b)

# subtraction

a = 90
x = 40
print(a-x)

# multiplication
a = 25
y = 25
print(a*y)

# division

x = 150
y = 30
print(x/y)

#floor division

x = 250
y = 50
print(x//y)

# modulus

x = 200
y = 60
print(x%y)

#power of square
a = 25
print(a**2)

#power of cube
a = 30
print(a**3)

# 2 Assignment operators
# code 1:

a = 20
print(a)

# code 2:
x = 10
x +=50
print(x)

#code 3:
a = 20
a -= 2
print(a)

#code 4:
x = 10
x *= 5
print(x)

# code 5:
a = 30
a /= 3
print(a)

# code 6:
x = 20
x %= 3
print(x)

# code 7:
a = 50
a //= 10
print(a)

# code 8:
x = 5
x **= 3
print(x)

# comarison Operators

a = 20
b = 15
print(a==b)

print(10!=5)

print(10>5)

print(20>30)

print(10<=20)

print(20>=30)

#Logical Operators

a = 20
print(a>5 and a<30)

a =10
print(a>15 or a<20)

a = 10
print(not(a>5))

# Identity operators

a = [10,20,30]
b = a

print(a is b)

a = [1,2,3]
b = [1,2,3]
print(a is not b)

#Membership Operators

numbers = [10,20,30,40]
print(20 in numbers)

numbers = [20,30,40,50]
print(40 not in numbers)


# Bitwise Operators

print(5&3)

print(5|3)

print(5^3)

print(5<<1)

print(5>>1)

# Mini Projects

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

print("Addition:",a+b)
print("subtraction:",a-b)
print("multiplication:",a*b)
print("Division:",a/b)

#Marks Comparison

math = 80
science = 90
english = 70

total = math + science + english
average = total/3

print("Total",total)
print("Average",average)
print("Science highest:", science>math and science>english)

#Eligibility Chacker

age = int(input("Enter your age:"))
has_id =True

print(age>= 18 and has_id)