# # # d={"brand": "Ford", "Model": "Mustang", "Year": 2000}
# # # print(d)
# # # #datatype
# # # d1={"car": "GLi", "model": 2020, "price": 4000000}
# # # print(d1) 
# # # print(type(d1))# Dictionary as a object with datatype dict

# # # #dictionary as constructor:
# # # thisdict=dict(name= "ali", age= 20, grade= 10)
# # # print(thisdict)

# # # Python Collections (Arrays)
# # # There are four collection data types in the Python:

# # # List is a collection which is ordered and changeable. Allows duplicate members.
# # # Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
# # # Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# # # Dictionary is a collection which is ordered** and changeable. No duplicate members.

# # #acces items
# # d2={"type" : "Fruit", "Name" : "Mango", "Price" : "500"}
# # x=d2["Price"]
# # print(x)
# # y=d2["Name"]
# # print(y)
# # z=d2.get("type") # we can access through .get() method
# # print(z)
# # a=d2.keys()
# # print(a)
# # b= d2.keys()
# # print(b)

# # #ADd new key
# # car= {"Type": "car", "Name":"Grandy"}
# # print(car)
# # #add new 
# # car['color']="white"
# # print(car)
# # #using get values
# # x = car.values()
# # print(x)
# # #add new values:
# # car["year"] = 2020

# # print(x) 
# # #Get Items
# # #he items() method will return each item in a dictionary, as tuples in a list.
# # u=car.items()
# # print(u)
# # #Check if Key Exists
# # #todetermine if a specified key is present in a dictionary use the in keyword:
# # if "name" in car:
# #     print("yes this is present in this car")
# # else:
# #  print("not found:")
# #  # #Set
# # # Sets are used to store multiple items in a single variable.
# # # A set is a collection which is unordered, unchangeable*, and unindexed.
# # thisset={"apple", "banana", "cherry", True, 1, 2}
# # print(thisset)

# # # False and 0 is considered the same value:

# # thisset = {"apple", "banana", "cherry", False, True, 0}

# # print(thisset)

# # #list
# # #list are used to store  multiple items in single variable
# # #List are items changeable,allow duplicate and ordered.
# # l1=["cherry", "name", "pakitan"]
# # print(l1)
# # l2=["ssss", "laptop", "your"]
# # print(l2)

# # thislist = ["apple", "banana", "cherry", "apple", "cherry"]
# # print(thislist)

# #Generator Expression
# #A generator expression is a concise way to create an iterator that generates values one at a time (lazily) instead of creating and storing all values in memory at once.

# # #Enumuratefunction:
# # marks=[1, 2, 3, 4, 5, 6, 7, ]
# # for index, mark in enumerate(marks):  
# #   print(mark)  
# #   if(index == 3):
# #     print("ali", "Amazing")
 
#    #zip
   
# names = ["Ali", "usman", "ahmed"]
# scores = [85, 92, 78]

# # Combine the lists
# result = zip(names, scores)

# print(list(result)) 

# #lambdafunction
# # def double(x):
# #     return x*2

# # print(double(5))
# double = lambda x: x*2
# print(double(5))
# cube = lambda y: y*y*y
# print(double(3))
# def apply(fx, value):
#     return 6 + fx(value)

# #robust validation
# while True:
#     try:
#         age = int(input("Enter your age: "))

#         if age <= 0:
#             print("Age must be greater than 0")
#         else:
#             break

#     except ValueError:
#         print("Please enter a valid number")

# print("Your age is:", age)

# #map
# l = [1, 2, 3, 5, 6]
# newl= list(map(cube, l))

# print(newl)

    #try
# try:
#     num = int(input("Enter a number: "))
#     print("You entered:", num)

# except:
#     print("Invalid input! Please enter a number.")