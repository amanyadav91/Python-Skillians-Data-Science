#Set
# aman={
#     "name":"aman",
#     "age": 20,
#     "city": "delhi",
#     "hobbies":["coding", "gaming", "reading"],
#     "education": {
#         "school": "delhi public school",
#         "college": "chandigarh university]",
#         "degree": "bachelor of engineering"
#            }
# }
# print(aman)
# print(type(aman))
# print(aman["name"])
# print(aman["education"]["college"])
# print(aman["hobbies"][0])

#using input function to take user input
dict1={}
d=input("Enter the number of items: ")
for i in range(int(d)):
    key=input("Enter the key: ")
    value=input("Enter the value: ")
    dict1[key]=value
print(dict1)
# .get use to get the value of a key
print(dict1.get("name")) 
# .keys() use to get all the keys in a dictionary
print(dict1.keys()) 
# .values() use to get all the values in a dictionary
print(dict1.values())   
   