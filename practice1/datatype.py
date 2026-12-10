# # marks = [12,45,76,87,24]
# # marks.sort()
# # print(marks)

# # marks.sort(reverse=True)
# # print(marks)

# # print(max(marks))
# # print(min(marks))
# # print(sum(marks))

# #print(marks.count(45))

# #marks = [70, 80, 90, 60, 85]
# # marks.remove(90)
# # print(marks)
# # marks.pop(2)
# # print(marks)
# # marks.sort()
# # print(marks)

# #Tuple -=-=-=-=-=-=-=-=-

# # marks = (80, 90, 75, 85, 95, 80, 75)
# # print(marks)
# #print(type(marks))

# #print(marks[0:3])
# # print(len(marks))
# # print(marks[3])

# # print(marks.index(85))

# # print(marks.count(80))

# # for i in marks:
# #     print(i)

# # total = 0
# # for i in marks:
# #     total=total+i
# # print("total marks=",total)

# # a = int(input("enter a number"))
# # for i in range(1,11):
# #     print(i*a)

# # product = ("Laptop", 45000, "Electronics")
# # print("product = ",product[0])
# # print("Price = ",product[1])
# # print("category = ",product[2])

# # Marks=(80, 70, 90, 60, 100)
# # print(sum(Marks)/len(Marks))

# # sets-------+++___+_+_+_-=-

# #A = {80, 90, 80, 70, 90, 60}
# # B = {80, 90, 75, 85, 95, 80, 75}
# # # print(marks)
# # # customers = ["Ali", "Rahul", "Ali", "Sara", "Rahul"]
# # # unique_customers = set(customers)
# # # print(unique_customers)

# # print(A|B)
# # print(A&B)
# # print(A-B)

# # A.add(40)
# # print(A)
# # A = {80, 90, 80, 70, 90, 60}

# # A.add(40)

# # print(A)

# # Dictionary _+_+__+__+----=--==

# # student = {
# #     "Name": "Ali",
# #     "Age": 18,
# #     "Marks":67
# # }
# # # print(Student["Name"])
# # student["Marks"] = 95
# # print(student)

# # student["city"] = "Delhi"
# # print(student)

# # student.pop("Age")
# # print(student)

# # for key, value in student.items():
# #     print(key,":",value)

# # print(student.get("city"))
# # print(student.get("Name"))

# # print(student.get("city", "not available"))

# # students = {
# #     "Ali": 85,
# #     "Rahul": 72,
# #     "Sara": 90,
# #     "Aman": 65,
# #     "Neha": 95
# # }
# # for name,marks in students.items():
# #     print(name, ":", marks)

# # total = 0
# # for marks in students.values():
# #     total = total + marks

# # print(total)

# # total = 0
# # for marks in students.values():
# #     total += marks

# # average = total/len(students)
# # print(average)

# # print(max(students.values()))
# # print(min(students.values()))
# # for name, marks in students.items():
# #     if marks >= 40:
# #         print(name, "pass")
# #     else:
# #         print(name, "fail")

# # students = {
# #     "Ali": 80,
# #     "Rahul": 35,
# #     "Sara": 90,
# #     "Aman": 25
# # }
# # print(students.values())

# # for name, marks in students.items():
# #     print(name, marks)

# # total = 0
# # for marks in students.values():
# #     total += marks
# # print(total)

# #print(max(students.values()))
# # for name, marks in students.items():
# #     if marks >= 40:
# #         print(name, "pass")
# #     else:
# #         print(name, "fail")

# def greet(name):
#     print("hello",name)
# # greet("sara")
# def add(a,b):
#     print(a+b)
# # add(330, 233)
# # def sum(a,b):
# #     return a+b
# # result = sum(34, 53)
# # print(result)

# def total_sales(sales):
#     total  = sum(sales)
#     return total
# daily_sales = [1000,2200,3000,930]
# result = total_sales(daily_sales)
# # print("total sales = ", result)

# def plus(a, b):
#     return a + b

# # print(plus(10, 19))

# # add = lambda a, b: a + b
# # print(add(10, 192))

# square = lambda x: x*x
# # print(square(5))

# double = lambda x: x * 2
# # print(double(5))
# greater = lambda a, b: a if a>b else b
# # print(greater(29,38))

# percentage = lambda marks, total: (marks/total)*100
# # print(percentage(399, 500))

# # greet("neha")

# sales = [1000, 1500, 2000, 2500]
# double_sales = list(map(lambda x: x*2, sales))
# # print(double_sales)

