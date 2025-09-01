# cleaning data: it means fixing the bad data in your data set.
# Bad Data could be : empty cell, data in wrong format, duplicate data and wrong data.
# empty cell: it will give you wrong details ALWAYS. We will have to remove thee rows always that contain the bad data.
# loading and reading the original dataframes
import pandas as pd
df = pd.read_csv('dirtydata.csv')
print(df.to_string())

# here we will return a new data frame with no empty cell.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
dfnew = df.dropna()
print(dfnew.to_string())

# if at any case you want to change the original dataframe, then use the inplace = True argument.
# it will remove the rows containing the NULL(NaN) values.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
df.dropna(inplace= True)
print(df.to_string())

# replacing the empty value: we will use the fillna().
# Which will allow us to replace the empty cell with a value.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
df.fillna(130,inplace= True)
print(df.to_string())

# to replace only the empty value for one column, you need to specify the column name.
import pandas as pd
df = pd.read_csv('dirtydata.csv')
df["Calories"].fillna(130,inplace= True)
print(df.to_string())