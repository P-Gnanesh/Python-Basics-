course = "Python Programming"
print(course)


#For formatting pupose use """  """(triple code)

message = """
Hi Gnanesh,

     This is an informative subject.
"""
print(message)

#Built in functions of Strings

#1)Length fucntion
name = "Vardhan"
print(len(name))

print(name[4])
print(name[-1]) # it considers the last character to be in -1 

#Slicing a string

print(course[3:7])
print(course[0:3])
print(course[0:])
print(course[:5])
print(course[:]) # copy of a string

fruit="Apple"
print(fruit[1:-1])

#Escape Sequences
#1) \'
#2) \"
#3) \\
#4) \n

sample= "Gnanesh'Naidu"
print(sample)
sample_02= 'Gnanesh"Naidu'
print(sample_02)
sample_03 ="Programming\"Language"
print(sample_03)
sample_04="Programming\nLanguage"
print(sample_04)
sample_05 ="Programming\\Language"
print(sample_05)


#Concatenation

first = "Gnanesh"
last = "Naidu"
full = first +" "+last
print(first,last,full)

#Formatted Strings(f)

full_01 = f"{first} {last}"
print(full_01)

full_02 = f"{len(first)} {len(last)}"
print(full_02)

full_03 =f"{first} {9-4}"
print(full_03)

first="John"
last='Smith'
mssg=f"{first} [{last}] is a coder"
print(mssg)


#String Mathods

num1 = "Knowledge_Gives_Power"
print(len(num1))
print(num1.capitalize())
print(num1) # original string doesnt get chnaged
print(num1.upper())
print(num1.lower())
print(num1.title()) #capitalize the first letter
num2= "  Knowledge_Gives_Power"
print(num2.strip())#removes the blank spaces at the beginning
print(num2.lstrip())
num3="Knowledge_Gives_Powereee "
print(num3.rstrip())
print(num1.find("Giv")) # it gives the index of Giv

print(num1.find("giv")) #the substring is not found in the string

print(num1.replace("P","J"))

print("Pro" in course ) #it gives the boolean 









