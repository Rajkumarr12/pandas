import pandas as pd
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70]
        })
df = pd.DataFrame(data)
print(df)
df.info()
# Check for null values
print(df.isnull())
# Total count of null values
print(df.isnull().sum())
