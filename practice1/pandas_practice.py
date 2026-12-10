# import pandas as pd
# # print(pd.__version__)

# data = {
#     "name": ["ali","sara","rahul","mohit"],
#     "marks": [80,70,89,87],
#     "city" : ["Delhi", "Mumbai", "Jaipur","jaipur"]
# }
# df = pd.DataFrame(data)
# # print(df)

# # print(df.head())
# # print(df.tail())

# print(df.shape)
# df.info()
# print(df.columns)
# import pandas as pd
# data = {
#     "name": ["ali","sara","rahul","mohit"],
#     "marks": [80,70,89,87],
#     "city" : ["Delhi", "Mumbai", "Jaipur","jaipur"]
# }
# df = pd.DataFrame(data)
# print(df["name"])

# print(df[["name","marks","city"]])

# print(df["marks"].mean())

# import pandas as pd
# data = {
#     "name": ["ali","sara","rahul","aman"],
#     "marks": [80,90,65,75],
#     "city": ["delhi","mumbai","jaipur","delhi"]
# }

# df = pd.DataFrame(data)

# # print(df.iloc[2])
# # print(df.iloc[0:1])

# print(df.iloc[1,2])
# import pandas as pd
# data = {
#     "name": ["ali","sara","rahul","aman","khushi"],
#     "marks": [80,90,65,75,82]
# }

# df = pd.DataFrame(data)

# print(df[df["marks"]>75])
# print(df[(df["marks"]>70)& (df["marks"]<85)])
# print(df[df["marks"] == 80])
# print(df.iloc[0:2])

# print(df[(df["marks"]>80)| (df["marks"] >85)])

# import pandas as pd

# data = {
#     "Name": ["Ali", "Sara", "Rahul", "Aman"],
#     "Marks": [80, 90, 35, 75]
# }

# df = pd.DataFrame(data)

# df["city"] = ["delhi","mumbai","jaipur","delhi"]
# # print(df)
# df["new marks"] = df["Marks"] + 5
# # print(df)

# # df = df.drop("city", axis=1)
# # print(df)

# df["age"]= [18,22,23,19]
# # p[=-rint(df)

# df["bonus"] = df["Marks"] +10
# # print(df)

# df = df.drop("age", axis = 1)
# print(df)
# import pandas as pd

# data = {
#     "Name": ["Ali", "Sara", "Rahul", "Aman"],
#     "Marks": [80, None, 65, None]
# }

# df = pd.DataFrame(data)

# print(df)

# print(df.isnull())
# print(df.isnull().sum())
# print(df.dropna())

# df["Marks"] = df["Marks"].fillna(0)
# print(df)

# print(df.isnull())
# print(df.isnull().sum())
# df["Marks"] = df["Marks"].fillna(50)
# print(df)

# import pandas as pd

# data = {
#     "Name": ["Ali", "Sara", "Rahul", "Aman"],
#     "Marks": [80, 90, 35, 75]
# }

# df = pd.DataFrame(data)
# print(df.sort_values("Marks"))
# print(df.sort_values("Marks", ascending=False))
# print(df.sort_values("Name",ascending=False))

# import pandas as pd
# data = {
#     "Name": ["Ali", "Sara", "Rahul", "Aman", "Priya"],
#     "City": ["Delhi", "Mumbai", "Delhi", "Mumbai", "Delhi"],
#     "Marks": [80, 90, 70, 60, 85]
# }

# df = pd.DataFrame(data)
# print(df.groupby("City")["Marks"].sum())
# print(df.groupby("City")["Marks"].mean())
# print(df.groupby("City")["Marks"].max())
# print(df.groupby("City")["Marks"].min())

# print(df.groupby("City")["Marks"].agg(["mean","max","min","sum"]))
# import pandas as pd

# data = {
#     "Name": ["Ali", "Sara", "Rahul", "Aman", "Priya"],
#     "City": ["Delhi", "Mumbai", "Delhi", "Mumbai", "Delhi"],
#     "Marks": [80, 90, 70, 80, 85]
# }

# df = pd.DataFrame(data)

# print(df["City"].value_counts())
# print(df["City"].unique())
# print(df["City"].nunique())
# print(df["Marks"].value_counts())
# print(df["Marks"].unique())

import pandas as pd

data = {
    "Name": ["Ali", "Sara", "Rahul", "Aman", "Priya"],
    "Marks": [80, 90, 70, 60, 85]
}

df = pd.DataFrame(data)
print(df["Marks"].describe())
print(df["Marks"].std())
