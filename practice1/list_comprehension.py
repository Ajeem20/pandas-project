# numbers = [1,2,4,2,4,2]
# # square = []
# # for i in numbers:
# #     square.append(i*i)
# # print(square)

# # square = [i * i for i in numbers]
# # print(square)

# prices = [123,465,567,676]
# # new_prices = [x+18 for x in prices]
# # print(new_prices)

# numbers = [1,2,3,4,5,6,7]
# # even = []
# # for x in numbers:
# #     if x %2 == 0:
# #         even.append(x)
# # print(even)

# # even = [i for i in numbers if i %2 == 0]
# # print(even)

# # sales = [500, 1200, 800, 2000, 1500]
# # # highest_sales = [i for i in sales if i >= 1000]
# # # print(highest_sales)

# # marks = [80, 35, 90, 25, 60]
# # result = ["pass" if i >=40 else "fail" for i in marks]
# # # print(result)

# # sales = [500, 1500, 800, 2000, 3000, 700]
# # sales1 = [i + 100 for i in sales ]
# # print(sales1)

# # sales2 = [i for i in sales if i >= 1000]
# # print(sales2)

# # sales3 = [i *2 for i in sales]
# # print(sales3)

# # def double(i):
# #     return i * 2
# # numbers = [10,20,30,40]
# # result = map(double, numbers)
# # print(list(result))

# # def square (x):
# #     return x*x
# # numbers = [10,20,30,40]
# # result = map(square, numbers)
# # print(list(result))

# # result = list(map(lambda i : i*3,numbers))
# # print(result)

# sales = [1000, 1500, 2000, 2500]
# # result = list(map(lambda i : i + 500, sales))
# # print("original sales",sales)
# # print("updated sales",result)

# # data = ["100", "200", "300", "400"]
# # result = list(map(int,data))
# # print(result)
# # print(type(result))

# # result1 = []
# # for i in sales:
# #     result1.append(i*2)

# # result2 = list(map(lambda i : i*2, sales))
# # result3 = [i*2 for i in sales]
# # print(result1)
# # print(result2)
# # print(result3)

# result1 = list(map(lambda i : i + 100, sales))
# result2 = list(map(lambda i : i*2, sales))
# result3 = list(map(lambda i : i/10, sales))
# print(result3)
# print(result2)
# print(result1)

# numbers = [10,34,45,30,13,16]
# result = list(filter(lambda i: i >20, numbers))
# print(result)

# even_numbers = list(filter(lambda i: i%2==0,numbers))
# print(even_numbers)

# odd_numbers = list(filter(lambda i: i %2 != 0, numbers))
# print(odd_numbers)

# sales = [500, 1500, 800, 2500, 3000, 700]
# # high_sales = list(filter(lambda i: i >1500, sales))
# # print(high_sales) 
 
# a = list(map(lambda i: i*5, sales))
# b = list(filter(lambda i: i>2000, sales))
# print(a)
# print(b)

# for i in range(3):
#     print(i)

# a = float(input("enter a number"))
# b = float(input("enter a number"))
# command = int(input("enter a number"))
# if command == 1:
#     print(a+b)
# elif command == 2:
#     print(a-b)
# elif command == 3:
#     print(a*b)
# elif command == 4:
#     if b != 0:
#         print(a/b)
#     else:
#         print("not defined")
# else:
#     print("invalid choice")

# marks = [34,56,64,43,67,75,85]
# print(sum(marks))
# print(max(marks))
# print(sum(marks)/len(marks))
# print(min(marks))
# passing = [i for i in marks if i >=40]
# print(passing)

# a = {80,90,80,70,90,60}
# print(a)
# a.add(40)
# print(a)
# a.remove(70)
# print(a)
# print(len(a))

# student = {
#     "Name": "Ali",
#     "Age": 18,
#     "Marks":67
# }
# print(student.values())
# print(student["Name"])
# student["Marks"] = 78
# print(student)
# student["city"] = "delhi"
# print(student)

# def add(a,b):
#     return a+b
# result = add(38,24)
# print(result)

# multifply = lambda a,b: a*b
# print(multifply(4,7))

# numbers = [12, 25, 30, 45, 50, 65, 70]
# # # even = [i for i in numbers if i %2 == 0]
# # # print(even)
# # greater = [i for i in numbers if i >=40]
# # print(greater)

# square = list(map(lambda i: i*i, numbers))
# print(square)

# greater = list(filter(lambda i : i>40, numbers))
# print(greater)
import pandas as pd

df = pd.read_csv("students.csv")

print(df)