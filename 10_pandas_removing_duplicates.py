# removing the duplicate values. First we need to discover the duplicate values via duplicate() method.
# loading and reading the original dataframes() method.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
print(df.duplicated())

# removing the duplicate from the data set . via drop_duplicates()
import pandas as pd
df = pd.read_csv('dirtydata.csv')
df.drop_duplicates(inplace= True)
print(df.to_string())