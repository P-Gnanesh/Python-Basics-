age=int(input("Enter your age:"))
print(age)

#Exception - an exception is a kind of error that will crash the programm so to prevent that as a programmer we do use try and except method

try:
  age=int(input("Enter your age:"))
  print(age)
except ValueError:
  print("Invalid value")


try:
  age=int(input("Enter your age:"))
  income= 20000
  risk=income / age
  print(age)
except ZeroDivisionError:
  print("Age can never be zero")
except ValueError:
  print("Invalid value")
