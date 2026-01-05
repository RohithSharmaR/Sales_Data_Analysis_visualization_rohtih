#Import Libraries
import matplotlib.pyplot as plt
import pandas as pd

#loading data set 
df=pd.read_csv('C:\Data_Scientist_prac\week_4_Matplotlib\data_analysis_project\data\sales_data.csv')

# quick check
print(df.head())

# data Cleaning 
# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Check missing values
print(df.isnull().sum())


# Create Month column
df['Month'] = df['Date'].dt.month_name()

# ===== Testing: Data Validation =====
assert not df.empty, "Dataset is empty"

required_columns = [
    'Date', 'Product', 'Quantity',
    'Price', 'Customer_ID', 'Region', 'Total_Sales'
]

for col in required_columns:
    assert col in df.columns, f"Missing column: {col}"

assert pd.api.types.is_datetime64_any_dtype(df['Date']), "Date conversion failed"
assert df.isnull().sum().sum() == 0, "Missing values found"

print("✅ Data loading & cleaning tests passed")

#Total Sales
total_sales = df['Total_Sales'].sum()
print(f"{total_sales} Total_sales ")
#  Result: ₹12,365,048


#Sales by Product
Sales_by_product=df.groupby('Product')['Total_Sales'].sum()
print(f"{Sales_by_product} sales grouped by product")
#Insight:
#Laptop generates highest revenue
#Tablet & Phone perform well
#Headphones & Monitor are lower


#Monthly Sales
monthly_sales=df.groupby(df['Date'].dt.to_period('M'))['Total_Sales'].sum()
print(monthly_sales)
#Insight:
#Sales peak in March
#Drop in April

#Sales_By_Region 

sales_by_region=df.groupby('Region')['Total_Sales'].sum()
print(sales_by_region)
#Insight:
#North & South lead
#West underperforms

#Bar Chart – Sales by Product
plt.figure()
Sales_by_product.plot(kind='bar')
plt.title('Sales by product category')
plt.xlabel('Prodcut')
plt.ylabel('total_sales')
plt.savefig('visualizations/sales_by_product.png', bbox_inches='tight')
plt.show()


#Line-Chart  -Monthly Sales Trend 
plt.figure()
monthly_sales.plot(kind='line')
plt.title('Monthly Sales Trend ')
plt.xlabel('Month')
plt.ylabel('Total_Sales')
plt.savefig('visualizations/monthly_sales_trend.png', bbox_inches='tight')
plt.show()


plt.figure()
plt.pie(sales_by_region,labels=sales_by_region.index ,autopct='%1.1f%%')
plt.title('Sales Distribution By Region')
plt.savefig('visualizations/sales_by_region.png', bbox_inches='tight')
plt.show()

