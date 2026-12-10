import pandas as pd
import numpy as np
df = pd.read_csv("superstore_sales_200.csv")
# print(df)

# #top 5 columns
# # print(df.head())

# #check dataset dimensions
# # print(df.shape)


# #check column and row information
# # print(df.info())

# #statical summary
# # print(df.describe())

# # check missing values
# # print(df.isnull())

# # check duplicate records
# # print(df.duplicated())

# # check unique values
# # for col in df.columns:
# #     print(col, ":", df[col].unique)

# # convert order date into datetime
# # print(df['Order_Date'] == pd.to_datetime(df['Order_Date']))

# # print(df.info)

# #check categorical values
# # print("Category:")
# # print(df['Product'].unique)

# # print("\nCity:")
# # print(df['City'].unique())

# # print("\nPayment Methos:")
# # print(df['Payment_Mode'].unique())

# # total sales
# # total_sales = df['Total_Sales_INR'].sum()
# # print("total_revenue", total_sales)

# # print(df.head(10))

# # print(df.tail(5))

# # print(df.dtypes)

# # print(df.isnull().sum())

# # print(df["Total_Sales_INR"].sum())

# # print(df["Total_Sales_INR"].min())
# # print(df["Total_Sales_INR"].max())

# # print(df["Quantity"].sum())
# # print(df.groupby("City")["Total_Sales_INR"].sum())

# # print(df.groupby("Category")["Total_Sales_INR"].sum())

# # top 5 products by revenue
# # print(
# #     df.groupby("Product")["Total_Sales_INR"]
# #     .sum()
# #     .sort_values(ascending=False)
# #     .head(5)
# # )

# # print(
# #     df.groupby("Customer_Name")["Total_Sales_INR"]
# #     .sum()
# #     .sort_values(ascending=False)
# #     .head(5)
# # )

# #count orders in each city
# # print(df["City"].value_counts())

# # print(df["Payment_Mode"].value_counts())

# # average_order = df["Total_Sales_INR"].sum() / df["Order_ID"].nunique()
# # print(average_order)

# # category_sales = df.groupby("Category")["Total_Sales_INR"].sum()

# # percentage = (category_sales / df["Total_Sales_INR"].sum()) * 100

# # print(percentage)



# # city_sales = df.groupby("City")["Total_Sales_INR"].sum()

# # print(city_sales.idxmax())
# # print(city_sales.max())

# sales = np.array(df["Total_Sales_INR"])
# # print(np.mean(sales))
# # print(np.median(sales))
# # print(np.std(sales))


# # print(sales[sales > 5000])

# # print(np.sum(sales < 1000))



# top 10 customers based on revenue
# result = df.groupby("Customer_Name")["Total_Sales_INR"].sum()
# print(result.sort_values(ascending=False).head(10))

# city which highest average order value
# print(df.groupby("City")["Total_Sales_INR"].mean().idxmax())
# print(df.groupby("City")["Total_Sales_INR"].mean().max())

# most popular product in each category
# result = df.groupby(["Category", "Product"])["Quantity"].sum()
# print(result.groupby(level=0).idxmax())

# products that have never been sold more than twice in a single order
# result = df.groupby("Product")["Quantity"].max()
# print(result[result <=2])

# customers who have placed more than 3 orders.
# orders = df.groupby("Customer_Name")["Order_ID"].nunique()
# print(orders[orders > 2])

# orders where quantity is greater than 3 and sales exceed ₹5,000.
# result = df[
#     (df["Quantity"] > 3) &
#     (df["Total_Sales_INR"]> 5000)
# ]
# print(result)