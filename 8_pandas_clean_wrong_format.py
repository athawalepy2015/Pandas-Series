# Data in wrong format: to fix this problem, there are 2 ways:
# removing the rows or convert all the cells in the same format.
# loading and reading the original dataframe.
import pandas as pd
df = pd.read_csv('data.csv')
print(df.to_string())

# now let's try to convert all the cells in the date column into dates. Via to_datetime()
import pandas as pd
df = pd.read_csv('dirtydata.csv')
df['Date'] = pd.to_datetime(df['Date'], format='mixed')
df.dropna(subset=['Date'], inplace= True)
print(df.to_string())