# Viewing the data: one of the most used method
# for a quick overview of the dataframe is the head() method.
# This method returns the headers and a specified number of rows.
# We will print the first 10 rows
import pandas as pd
df = pd.read_csv('data.csv')
# head() will display only 5 rows
print(df.head())

# But here it will display 10 rows
import pandas as pd
df = pd.read_csv('data.csv')
print(df.head(10))

# tail(): here it will display last 10 rows
import pandas as pd
df = pd.read_csv('data.csv')
print(df.tail(10))

# What if you want the information about the data in the dataframe: via info()
import pandas as pd
df = pd.read_csv('data.csv')
print(df.info())

