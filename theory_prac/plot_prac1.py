import matplotlib.pyplot as plt

categories=['Electronics','Clothing','Grocery','Furniture']
sales =[45000 ,30000 ,52000 ,28000]

plt.figure(figsize=(8,6))
plt.bar(categories,sales)
plt.title('Sales by product category')
plt.xlabel('Product Category')
plt.ylabel('Sales Amount')
plt.grid(True)
plt.show()