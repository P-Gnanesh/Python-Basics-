x = 1
x = 1.1
#x=1+2j

#complex numbers

#Arthimetic Operators

print(10+3)
print(10-3)
print(10*3)
print(10/3)
print(10//3)
print(10%3)
print(10 ** 3)

#assignment Operators

y=10
y=y+3 #x+=3
print(y)


#built in functions
import math
print(round(2.9))
print(abs(-3.4))

print(math.ceil(2.2))
print(math.floor(5.8))
print(math.factorial(6))

#For more math functions go too python 3 math module

#taking input 

name=input('What is your name?')
print('My name is ' + name)

person_name = input("What is your name?")
favo_color = input('What is your favourite color?')
print(person_name + ' likes ' + favo_color)

#Type Conversion

#x=input("x: ")
#print(type(x))
#y=x+1
#print(type(y))
#print(x)
#print(y)

#the input taken from the user will always be in a string format which is why we would get a type error

#for this we need to convert the string to the integer which is called as type conversion


x=input("x: ")
print(type(x))
y=int(x) + 1
z=float(x) + 3
print(y)
print(type(y))
print(f"x:{x},y: {y} ")

w=str(x) #type conversion to string doesnt have any chnages coz the input we get from the user is already in a string format so no need to reconvert to string again..

print(w)

#example 

weight_in_pounds = (float(input("weight: ")))
weight_kg = weight_in_pounds * 0.45
print(weight_kg)

#type conversion to boolean 

print(bool(0)) # bool(0) gives false
print(bool(1))
print(bool(-1))
print(bool("")) # emptey string will also give false


#Comparison Operators - output will be a bool value

x=(int(input("x: ")))
print(type(x))
y=(int(input("y: ")))
print(type(y))

print(x>y)
print(x<y)
print(x>=y)
print(x<=y)
print(x=="4")
print(x!=y)


#How to get the ASCII value of a letter in python

print(ord("G"))
print(ord("g"))

#Conditional Statements

temp = 45

if temp > 30:
  print("High Temp")
elif temp> 15 and temp < 30:
  print("Normal temp")
else:
  print("Low temp")


  #example

price=1000000
has_good_credit = True

if has_good_credit:
  down_payment=0.1*price
else:
  down_payment=0.2*price
print(f"Down payment: {down_payment}")

#ternary opeartor

age=17
mssg = "Eligible to vote " if age >=18 else "Not eligible to vote"
print(mssg)


#Logical Operators

#and
#or
#not


#Chaining comparison operators


#for ex: age should be between 18 and 25
age=22
if 18<=age<=65: #using chain comparison operators
  print("Eligible")


#Project - Weight Covertor Program..

weight_x = int(input("weight: "))
unit= input('(L)bs or (K)g:')

if unit.upper() == "L":
  converted=weight_x*0.45
  print(f"You are {converted} kilos")
else:
  converted=weight_x/0.45
  print(f"You are {converted} pounds")


   



  







