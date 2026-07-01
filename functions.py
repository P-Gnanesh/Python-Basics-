def function_use():
  print("Hello!!")
  print("Welcome aboard")
print("Start")
function_use()
print("Finish")



def function_use(first_name,last_name): #these are the parameters of te function that will store the values of the argumnets
  print(f"Hello {first_name} {last_name}! ")
  print("Welcome aboard")
print("Start")
function_use("Gnanesh" , "Naidu") # these values are called as the arguments that are passed to the functions 
print("Finish")

#Finding the odd number


def odd_num(num):
  if(num%2!=0):
    print("Odd_num")
  else:
    print("Even num");
num =int(input("Enter the number:"))
odd_num(num)


#the arguments are usually positional arguments that is they must be in a speciic order 

#For example:

def function_use(first_name,last_name): 
  print(f"Hello {first_name} {last_name}! ")
  print("Welcome aboard")
print("Start")
function_use("Naidu" , "Gnanesh") 
print("Finish")

# my name which was supposed to be Gnanesh Naidu has now changed to naidu Gnanesh so order of the arguments always matters oe else we get a different result.

#Keyword Arguments  - these are the arguments where the poistion doesnt matter

#Rule to remember:
#✅ Positional arguments → before keyword arguments
#✅ Keyword arguments → can be in any order

def function_use(first_name,last_name): 
  print(f"Hello {first_name} {last_name}! ")
  print("Welcome aboard")
print("Start")
function_use(last_name= "Naidu" , first_name = "Gnanesh") 
print("Finish")


#Functions that return values

def square(num):
  return num*num

num=int(input("Enter the number"))
ans=square(num)
print(ans)

#-------------------------------------------------
#if there is no return statement given  then it will print None
def square(num):
   print(num*num)

num=int(input("Enter the number"))
print(square(num))













  