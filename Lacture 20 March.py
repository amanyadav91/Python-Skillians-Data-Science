#tuples 
#tuples are immutable
#tuples are ordered
a=(1,2,3,4,5)
print(a)
print(type(a))  
print(a[-1])
print(len(a))
#for conveting tuple to list
b =(2,4,5,1,5,4,7,2,4,5,6,7,8,9,0)
arr=[]
for i in b:
    if i not in arr:
        arr.append(i)   
print(arr)
print(len(arr))
#nested tuple
t= (1,23,("aman", "kumar", "singh"), 4,5,6,7,8,9)
print(t)
print(t[1])
print(t[2][2][3])
# max and min in tuple
print(max(a))
print(min(a))
sum=sum(t[0:2])
print(sum)
length=len(t)
print(length)