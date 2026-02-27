import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\prane\Downloads\ecommerce.csv")
df["Date"]=pd.to_datetime(df["Date"])
print(df)

total_sales=df["Sales"].sum()
total_profit=df["Profit"].sum()
print("Total Sales:" ,total_sales)
print("Total Profit:",total_profit)

product_sales = df.groupby("Product")["Sales"].sum()
print(product_sales)

region_sales=df.groupby("Region")["Sales"].sum()
print(region_sales)
print(product_sales.idxmax())

fig,axs=plt.subplots(1,4,figsize=(14,7))
category_sales = df.groupby('Category')['Sales'].sum()
categories = category_sales.index
sales_values = category_sales.values
axs[0].bar(categories,sales_values)
axs[0].set_title("Category-Wise Sales Analysis")

region_sales = df.groupby('Region')['Sales'].sum()
axs[1].pie(region_sales,autopct="%1.1f%%")
axs[1].set_title("Region-Wise Sale Analysis")
axs[2].hist(df['Sales'], bins=20,color="green")
axs[2].set_title("Sales Distribution")
axs[3].boxplot(df['Sales'])
axs[3].set_title("Outlier Detection using BOX PLOTS")

plt.show()