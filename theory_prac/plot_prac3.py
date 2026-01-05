import matplotlib.pyplot as plt

expenses=['Rent','Food','Transport','Savings','Entertainment']
amount=[15000 ,8000 ,3000 ,5000 ,2000]
plt.figure(figsize=(7,7))
plt.pie(amount ,labels =expenses ,autopct='%1.1f%%' ,startangle=90)
plt.title('Monthly Espense Distribution') 
plt.show()