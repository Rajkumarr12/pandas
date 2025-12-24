import pandas as pd
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70]
        })
df = pd.DataFrame(data)
print(df)
# Group the DataFrame by 'Origin' column
grouped = df.groupby(by='Price')
# Compute the sum as per Origin State
# All the above function can be
# applied here like median, std etc
print(grouped.agg(['sum', 'mean']))
