# Write a program to accept the cost price of a car and dispaly the tax to be >100000 tax is 15% if >50000 and <=100000 tax is 10% and <=50000 tax is 5%
# car_price = int(input("Enter the car price: "))

# if car_price > 100000:
#     tax = car_price * 0.15
#     print("Tax is 15%")
# elif car_price > 50000 and car_price <= 100000:
#     tax = car_price * 0.10
#     print("Tax is 10%")
# elif car_price <= 50000:
#     tax = car_price * 0.05
#     print("Tax is 5%")
# else:
#     print("Invalid Price")

# print("Tax amount =", tax)

# # List and It's type 

# movie = ["dd", "kr", "sk", "tk" , 12, 54, 32, 1.2,544.44]
# print(movie)
# print(type(movie))
# print(movie[0])
# print(movie[1])


#Create a list of cars of size 5 print 1 and 3 car and update valye of 0 index car with a new name. print your final list 
cars = ["BMW", "Audi", "Mercedes", "Toyota", "Honda"]
print(cars)
print(cars[0])
print(cars[2])
cars[0] = "Ford"
print(cars) 