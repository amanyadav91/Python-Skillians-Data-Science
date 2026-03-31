#loop
# types of loop
# 1. for loop
# 2. while loop

# for loop
# syntax    
# for variable in sequence:
#     body of loop

for i in range (1,101):
   print(i)  

for letter in "python":
 print(letter)

for i in range (1,500,5):
    print(i)

for i in range (30,0,-1):
    print(i)
for i in range (97,123):
    print(chr(i))

for i in range (1 ,20,3):
#   print(i)
#   i+=3
  print(i)

# #write a program to print all multiples of 5 

for i in range (1,101,5):
        print(i)

#for taking input from user in dictionary and list

dict={}
n= int(input("enter the number of students: "))
for i in range (n):
    name= input("enter the name: ")
    marks= int(input("enter the marks: "))
    dict[name]=marks
print(dict)
# list input from user

list1=[]
a= int(input("enter the number of students: "))
for i in range (a):
    name= input("enter the name: ")
    marks= int(input("enter the marks: "))
    list1.append((name,marks))
print(list1)

