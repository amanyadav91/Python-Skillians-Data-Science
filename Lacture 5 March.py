print("Hello, World!")

a=int(input("Enter a number: "))
b=int(input("Enter another number: "))

if a > b:
    print("The first number is greater than the second number.")
elif a < b:
    print("The first number is less than the second number.")
else:
    print("The two numbers are equal.")
#Home work - \
# 1. Take age as input from user and check if person can vote or not    
# 2. Check if a number is even or odd .     
# 3. Take 3 number as input from user and print the largest of them all 

age = int(input("Enter your age :- "))
if age >= 18:
    print("Can Vote")
else:
    print("Not Eligible to Vote")

numb= float(input("Enter your Number"))
if numb % 2 == 0:
    print("Even")
else:    print("Odd")

num1=float(input("Enter first number"))
num2=float(input("Enter second number"))
num3=float(input("Enter third number")) 
if num1 > num2 and num1 > num3:
    print("Largest number is", num1)
elif num2 > num1 and num2 > num3:
    print("Largest number is", num2)
else:
    print("Largest number is", num3)
    