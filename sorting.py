import pandas as pd
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70]
        })
df=pd.DataFrame(data)
print(df)
# Sorting in Ascending order
print(df.sort_values('Price', ascending=True))
