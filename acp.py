L=[5,1,9,3,7]
import pandas as pd
s1=pd.Series(L,['a','b','c,','d','e'])
print(s1)
di={'runs by one player':20,'wickets':10,'score':200,'total century':2}
s1=pd.Series(di)
print(s1)
L=[[3,9,1,-4,5],[30,90,10,-40,50],[13,19,11,-14,15]]


df=pd.DataFrame(L)
print(df)
print(df.info())
import numpy as np
L=[[3,9,1,np.nan,5],[30,np.nan,10,-40,50],[13,19,11,-14,np.nan]]
df=pd.DataFrame(L)
print(df)
df=df.fillna('***')
print(df)
df=df.dropna(axis=1)
print(df)