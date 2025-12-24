import pandas as pd
data={'brand':['apple', 'google', 'apple', 'google'],
      'price':['10000', '30000', '40000', '50000'],
      'year':['2000', '2005', '2010', '2015']}
df=pd.DataFrame(data)
group=df.groupby('brand').min()
print(group)
