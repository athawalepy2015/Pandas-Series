# wrong Data: its only a WRONG data
# # loading and reading the original dataframes
import pandas as pd
df = pd.read_csv('dirtydata.csv')
print(df.to_string())

# here we will set "Duration" = 45 in row 7:
import pandas as pd
df = pd.read_csv('dirtydata.csv')
df.loc[7,"Duration"] = 45
print(df.to_string())

# for larger dataset: now here we will loop through all the values in "Duration" column,
# if the value is higher than 120 then set it to 120.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
for i in df.index:
    if df.loc[i,"Duration"] > 120:
        df.loc[i,"Duration"] = 120
print(df.to_string())

# you can also remove the rows for wrong data in larger dataset.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
for i in df.index:
    if df.loc[i,"Duration"] > 120:
        df.drop(i,inplace= True)
print(df.to_string())