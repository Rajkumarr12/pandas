import pandas as pd
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70]
        })
df=pd.DataFrame(data)
print(df)
# Pivot table
pivot = df.pivot(columns='Fruits',
                 values=['Price', 'Quantity'])
print(pivot)
