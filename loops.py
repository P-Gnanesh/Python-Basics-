print("For loops")
print("\n")

for num in range(3):
  print("Hello!! Gud Morning")
  print(num)
  print("Hello!! Gud Morning\n",num)
  print("Hello!! Gud Morning\n",num + 4)

#2 arguments
for num in range(1,5):
  print("Gnanesh", num , num * ".")

print("\n")


#3 arguments where the 3rd arg is a step function
for num in range(1,9,2):
  print("Gnanesh" , num, num * ".")

print("\n")

print("For else")


successful= True
for num in range(1,4):
  print("Attempt")
  if successful:
    print("Success")
    break

print("\n")

successful= False
for num in range(1,4):
  print("Attempt")
  if successful:
    print("Success")
    break
else:
  print("Attempted 3 times and failed")

print("\n")

successful= True
for num in range(1,4):
  print("Attempt")
  if successful:
    print("Success")
    break
else:
  print("Attempted 3 times and failed")


print("\n")
print("Nested LOOps")

print("\n")

a=(int(input("a: ")))
b=(int(input("b: ")))
c=(int(input("c: ")))

if a>b:
  if a>c:
    print("a is greater")
  else:
    print("c is greater")
elif b>c:
  print("b is graeter")
else:
  print("c is graeter")



print("\n")

for x in range(5):
  for y in range(3):
    print(f"({x},{y})")

print("\n")
  

#Iterables - range function and string itself 

print(type(5))
print(type(range(5)))

print("\n")

for x in "Program":
  print(x)


#while loops
count=0
n=5
while n<=10:
  count=count+1
  n=n+1
print(count)


i=1
while i<=5:
  print(i)
  i=i+1

print("Done")
  

#Project 

number_guess= 6
i=1
while i<=3:
  guess=int(input("Guess: "))
  i=i+1
  if guess==number_guess:
    print("You are succeeded")
    break
else:
  print("You have failed")








  