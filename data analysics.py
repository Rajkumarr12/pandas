import pandas as pd
import matplotlib
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange', 'Cherry'],
        'Quantity': [40, 20, 25, 10, 50],
        'Price': [80, 100, 50, 70,60]
        })
df=pd.DataFrame(data)
print(df)
print(df['Price'].mean())
print(df['Quantity'].sum())
print(df['Price'].median())
print(df['Price'].mode())
print(df['Quantity'].min())
print(df['Price'].max())
print(df.Fruits.unique())
print(df.plot.bar(x='Fruits', y=['Quantity', 'Price',]))
