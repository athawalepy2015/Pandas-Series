# Here we can also replace the empty cells using mean(), median(), mode().
# Calculate the MEAN and replace the empty values with it.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
x = df["Calories"].mean()
df["Calories"].fillna(x,inplace= True)
print(df.to_string())

# calculate the MEDIAN and replace any empty values in it.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
x = df["Calories"].median()
df["Calories"].fillna(x,inplace= True)
print(df.to_string())

# # calculate the MODE and replace any empty values in it.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
x = df["Calories"].mode()[0]
df["Calories"].fillna(x,inplace= True)
print(df.to_string())