# sidea= int(input("Enter the side of the triangle: "))
# sideb= int(input("Enter the side of the triangle: "))
# sidec= int(input("Enter the side of the triangle: "))

# if (sidea + sideb > sidec) and (sidea + sidec > sideb) and (sideb + sidec > sidea):
#     print("The sides can form a triangle.")
# else:
#     print("The sides cannot form a triangle.")   

# #Determine your electricity bill considering if first 100 units are rs 5/ unit next 100 7/unit above 200 10 per unit 
# units = int(input("Enter the number of units consumed: "))
# if units <= 100:
#     bill = units * 5
# elif units <= 200:
#     bill = 100 * 5 + (units - 100) * 7
# else:
#     bill = 100 * 5 + 100 * 7 + (units - 200) * 10
# print("Your electricity bill is: Rs.", bill)  
 
#  #Take cost price and selling price as input from user and check for  profit amount, loss amount, no profit or loss

# cost_price = float(input("Enter the cost price: "))
# selling_price = float(input("Enter the selling price: "))
# if selling_price > cost_price:
#     profit = selling_price - cost_price
#     print("Profit amount: Rs.", profit) 
# elif selling_price < cost_price:
#     loss = cost_price - selling_price
#     print("Loss amount: Rs.", loss) 
# else:    print("No profit, no loss.")

# # create a irctc ticket in which the age is less then 5 is free, age between 5 to 12 is 50% discount, age between 13 to 60 is full price and above 60 is 25% discount
# age = int(input("Enter your age: "))
# if age < 5:
#     print("Your ticket is free.")   
# elif age <= 12:
#     print("You get a 50% discount on your ticket.")
# elif age <= 60:
#     print("You need to pay the full price for your ticket.")
# else:    print("You get a 25% discount on your ticket.")

# #Write a program to check whether a student is Pass or Fail. If the student passes, then check the division:
# #Marks ≥ 60 → First Division
# #Marks ≥ 50 → Second Division
# #Marks ≥ 40 → Third Division
# #Marks < 40 → Fail

# mark= float (input("Enter the marks :"))
# if mark >= 40:

#     print("Pass")
#     if mark >= 60:
#         print("First Division")
#     elif mark >= 50:
#         print("Second Division")
#     else:
#         print("Third Division")
# else:
#     print("Fail")
# #wirte  code that define leap year or not

# year = int(input("Enter a year :-"))
# if (year %4 == 0 and year %100 !=0) or (year %400 == 0):
#     print(year, "is a leap year.")
# else:    
#     print(year, "is not a leap year.")

# #write a code to check the greatest of all four numbers
# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))    
# num3 = float(input("Enter the third number: "))
# num4 = float(input("Enter the fourth number: "))
# if (num1>=num2) and (num1>=num3) and (num1>=num4):
#     greatest = num1
# elif (num2>=num1) and (num2>=num3) and (num2>=num4):
#     greatest = num2
# elif (num3>=num1) and (num3>=num2) and (num3>=num4):
#     greatest = num3
# else:
#     greatest = num4
# print("The greatest number is:", greatest)  

# #check the cr is vowel or consonant
# if ch in["a","e","i","o","u","A","E","I","O","U"]:
#     print(ch, "is a vowel.")
# else:    print(ch, "is a consonant.")

#ternery operator
a= 10
a1= int(input("Enter a number: "))
print("Even") if a%2 == 0 else print("Odd")