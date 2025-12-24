import pandas as pd
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70]
        })
#create DataFrame
df=pd.DataFrame(data)
#Renaming column
df.rename(columns={'Fruits': 'FRUITS',
                   'Quantity': 'QUANTITY',
                   'Price': 'PRICE'},
          inplace=True)
print(df)
# Gather columns into rows.
print(pd.melt(df))
