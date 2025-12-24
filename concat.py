import pandas as pd
data = ({'Fruits': ['Mango', 'Apple', 'Banana', 'Orange'],
        'Quantity': [40, 20, 25, 10],
        'Price': [80, 100, 50, 70]
        })
df = pd.DataFrame(data)

data_1 = {'Fruits': ['Grapes', 'Pineapple'],
        'Quantity': [23, 17],
        'Price': [60, 30]
        }

# Create Pandas Dataframe with dictionary
df1 = pd.DataFrame(data_1)

# Concatenate df and df1
df2 = pd.concat([df, df1], axis=0,
                ignore_index=True)
print(df2)

data_2 = {'DISCOUNT': [5, 7, 10, 8, 6]}

# Create Pandas Dataframe with dictionary
discount = pd.DataFrame(data_2)

# Concatenate df2 and discount
df3 = pd.concat([df2, discount], axis=1)
print(df3)

