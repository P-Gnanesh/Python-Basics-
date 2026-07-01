# Tuples are immutable/ we cannot change or copy

tup = (1,2,3,4,5)
print(tup)
print(tup[0])
print(tup[-1])
print(tup[:])
print(tup[:-2])
print(tup[2:])


#tup[0] = 4 #we get a error mssg because tuple is immutable unlike list
print(tup) 

print(tup.index(4))
print(tup.count(5))



#Unpacking 

coordinates = (1,2,3,4)
w,x,y,z = coordinates
print(w,x,y,z)
