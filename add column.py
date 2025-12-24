import pandas as pd

data_1 = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange', 'Cherry'],
        'Quantity': [40, 20, 25, 10, 50],
        'Price': [80, 100, 50, 70,60]
        })
df=pd.DataFrame(data_1)
# Values to add
Origin = pd.Series(data=['BH', 'J&K',
                         'BH', 'MP',
                         'WB', 'WB'])

# Add a column in dataset
df['Origin'] = Origin

# Add a column using the existing columns values
df = df.assign(Paid_Price=lambda df:
               (df.Quantity * df.Price)\
               -(df.Quantity * df.Price)\
               *10)
print(df)
