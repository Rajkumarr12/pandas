import pandas as pd
df1 = pd.DataFrame({'Fruits': ['Mango', 'Banana',
                               'Grapes', 'Apple',
                               'Orange'],
                    'Price':  [60, 40, 75, 100, 65]})
df2 = pd.DataFrame({'Fruits': ['Apple', 'Orange', 
                               'Papaya',
                               'Pineapple', 'Mango', ],
                    'Price':  [120, 60, 30, 70, 50]})
print(pd.merge(df1, df2,
               how='left', on='Fruits'))
print(pd.merge(df1, df2,
               how='right', on='Fruits'))
print(pd.merge(df1, df2,
               how='inner', on='Fruits'))
print(pd.merge(df1, df2,
               how='outer', on='Fruits'))
