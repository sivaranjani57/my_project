# Food Delivery Sales and Customer Insights
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("food_delivery_sales_dataset.csv")

print(data.head())
print(data.describe())

# Sales by food category
sales = data.groupby("Food_Category")["Order_Amount"].sum()
sales.plot(kind="bar", title="Sales by Food Category")
plt.xlabel("Food Category")
plt.ylabel("Sales Amount")
plt.show()

# Customer order analysis
sns.countplot(data=data, x="Order_Time")
plt.title("Orders by Time")
plt.show()

print("Top Food Category:")
print(sales.idxmax())
