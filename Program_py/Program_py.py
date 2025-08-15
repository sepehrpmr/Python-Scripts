# from os import name


# print("Hello World")
# name ="Ali"
# age = 25
# print(name,age)

# x = "Hi this is a string"
# result = x.lower().split()
# print(result)

# numbers = [1, 2, 3, 4, 5]
# print(numbers[2])


# my_list = [1, 2, 3, 4, 5]
# my_list.remove(3)
# my_list.append(10)
# print(my_list)



from ctypes.wintypes import HFONT
import math


# nomre = {"jadi" :{"math" : 12 ,"programming" : 20 , "tarikh" :18} , "sara": {"math" : 18 ,"programming" : 20 , "tarikh" :20} }

# print(nomre["jadi"]["programming"])




# person = {"name": "Ali", "age": 25}
# print(person["name"])



# fruit_prices = {"apple": 1500 ,
#                 "banana": 1000 ,
#                 "orange": 1200
#                }          
# fruit_prices["banana"] = 1100
# del fruit_prices["apple"]
# print(fruit_prices)

# numbers = (10, 20, 30, 40)
# print(numbers[1])


# coordinates = (3 , 4)
# x1 , y1 = coordinates
# mabda = (0 , 0)
# x2 , y2 = mabda
# result = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
# print(result)



# chess = set()
# chess.add("sepehr")
# chess.add("dian")
# print(chess)


# sofal = set()
# sofal.add("sepehr")
# sofal.add("soheil")
# result = sofal.union[chess]
# print(result)



from xmlrpc.client import Boolean


# my_set = {1, 2, 2, 3, 4, 4, 5}
# print(my_set)














# SetA = {1, 2, 3, 4}
# SetB = {3, 4, 5, 6}

# # پیدا کردن اجتماع
# u = SetA.union(SetB)

# # پیدا کردن اشتراک
# i = SetA.intersection(SetB)

# # نمایش خروجی
# print(u)
# print(i)











#                                                                         # learn Boolean
# x = 5
# print(3 < x <= 7)
                                                                    # tamrin amalkarhaye moghaseyee dar python
                                                                          
# print("Type 3 numbers:")
# a = int(input())
# b = int(input())
# c = int(input())
    
                                                                         
          
# if a < b <= c:
#     print(True)
# else:
#     print(False)

                                                                         # learn if block

action = "Shoot"
score = 0

if action == "Shoot":
    print("oh shoot zad")
elif action == "pass":
    print("pass khobi bod")
elif action == "goal":
    print("goal khobi bod")
    score += 1
else:
    print("che kardi")
