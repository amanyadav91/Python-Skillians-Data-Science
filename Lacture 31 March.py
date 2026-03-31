#while loop
i=1
while i<=5:
 print(i)
 i=i+1

 #print the chocolates
 chocolate =10
while chocolate>0:
    print("I have", chocolate, "chocolates")
    chocolate=chocolate-1 

#print the even numers from 1 to 20
i=0;
while i<=20:
    i=i+2
    print(i)
#Print the sum of the first 10 natural nos using while loop
sum=1
i=1 
while i<=10:
    sum=sum+i
    i=i+1
print("The sum of the first 10 natural numbers is:", sum)
 
 #find the sum of the  ALL EVEN NUMER FROM 1 TO 50 in a number
SUM=0
i=0
while i<=50:
     i=i+2
     SUM=SUM+i
print("The sum of the even numbers from 1 to 50 is:", SUM)

#cunt of all divsile by 3 from 1 to 50
count=0
i=1 
while i<=50:
    if i%3==0:
        count=count+1
    i=i+1
print("The count of numbers divisible by 3 from 1 to 50 is:", count)

#wrrite the program to find fibonacci series up to n terms
n=int(input("Enter the number of terms: "))
a=0
b=1
print(a, b)
i=2
while i<n:
    c=a+b
    print(c)
    a=b
    b=c
    i=i+1


