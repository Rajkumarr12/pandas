import pandas as pd
import matplotlib.pyplot as Plt
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70],
        'Discount': ['5', '7', '10', '8']
        })
df = pd.DataFrame(data)
print(df)
print(df.plot.scatter(x='Price',y='Discount'))
print(df.plot.bar(x='Fruits', y=['Quantity', 'Price']))
Plt.show()
