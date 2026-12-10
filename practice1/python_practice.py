# marks = [45, 67, 32, 89, 56, 78, 91, 25, 64, 85]
# print(sum(marks))
# print(sum(marks)/len(marks))
# print(max(marks))
# print(min(marks))
# for i in marks:
#     if i >= 40:
#         print("pass")
#     else:
#         print("fail")

# a = [i for i in marks if i >70]
# print(a)

# sales = [1200, 2500, 1800, 3000, 2200, 1500, 4000]
# print(sum(sales))
# print(sum(sales)/len(sales))
# print(max(sales))
# a = [i for i in sales if i >2000 ]
# print(len(a))

# import numpy as np

# sales = np.array([200, 400, 600, 800, 1000, 1200, 1400])
# print(np.sum(sales))
# print(np.mean(sales))
# print(np.max(sales))
# print(np.min(sales))
# print(sales[sales>700])
# print(sales[sales<500])
# import numpy as np
# marks = np.array([
#     [80, 70, 90],
#     [60, 85, 75],
#     [90, 95, 88],
#     [45, 55, 65]
# ])
# print(np.sum(marks, axis = 1))
# print(np.mean(marks, axis = 1))
# print(np.max(marks, axis= 1))
# print(np.mean(marks,axis=0))

# import pandas as pd

# data = {
#     "Name": ["Aman", "Riya", "Rahul", "Priya", "Karan"],
#     "Age": [22, 25, 23, 28, 24],
#     "Salary": [20000, 30000, 25000, 40000, 35000],
#     "Department": ["IT", "HR", "IT", "Finance", "HR"]
# }

# df = pd.DataFrame(data)
# print(df)
# print(df.iloc[0:3])
# print(df["Salary"].mean())
# print(df["Salary"].max())
# print(df["Salary"]>25000)
# print(df["Name"])
# print(df.groupby("Department")["Name"].count())

# import pandas as pd

# df = pd.read_csv("students.txt")

# print(df)