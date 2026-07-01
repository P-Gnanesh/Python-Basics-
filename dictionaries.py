Person ={"name":" Gnanesh" ,
          "age" : 25 ,
          "is_verified " : True 
          }
print(Person)

print(Person.get("birthdate")) # if the dictionary doesnt contain the key birthdate thn instead of an error it will print None mssg
print(Person.get("birthdate","19-11-2005"))
print(Person)


user={"name_1" : "Gnanesh" , "age" : 23}

user["age"] = 26
print(user)
user["city"] = "New York"
print(user)




