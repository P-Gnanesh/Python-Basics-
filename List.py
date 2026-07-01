names=["John","Bob","Sarah","Igon"]
print(names)
print(names[0])
print(names[-1])
print(names[1:3])
print(names[:])
print(names[:3])
print(names[2:])
print(names)
names[0]="Anta" # we can changes the values of the original list
print(names)


#write a program to find the largest numbe in a list

num =[2,4,6,8,21,3,78]
max = num[0]

for i in num:
  if(i > max):
    max=i
print(max) 


#2D Lists

list_2d = [[1,2,3],[4,5,6]]
print(list_2d)

list_2d = [[1,2,3],[4,'Gnanesh',6]]
print(list_2d)

list_2d[0][1] = "Hello"
print(list_2d)


for row in list_2d:
  for j in row:
    print(j)
    

#List methods

num=[5,2,1,7,4]
num.append(15) #to add a numbar at the last
print(num)    

num.insert(3 , 99) # to add a number between any index
print(num)

num.remove(5) #to delete a number
print(num)

num.clear() # it removes all the elements in the list
print(num)

word =[3,5,1,8,0,25,5,78,47]
print(word)

print(word.pop()) # it removes and displays the last element in the list
print(word)
print(word.index(25)) # it displays the index of the num in the list

print(word.count(5)) # counts the number repeated in a list

word.sort()
print(word) # toarrange the num in oder

word.reverse() # to reverse a list
print(word)

word_2 = word.copy()
print(word_2)
word_2[4] = 16
print(word_2)
print(word)






 
