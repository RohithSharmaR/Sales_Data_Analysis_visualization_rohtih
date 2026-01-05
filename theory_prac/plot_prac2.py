import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
temperature = [18, 20, 25, 30, 35, 38]
plt.figure(figsize=(6,4))
plt.plot(months,temperature,marker='o',color='blue')
plt.title('Monthly Temperature chnages')
plt.xlabel('Month')
plt.ylabel('Temperatue (Celcius)')
plt.grid(True)
plt.show()