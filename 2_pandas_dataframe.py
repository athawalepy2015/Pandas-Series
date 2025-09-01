# DataFrame: Data sets in pandas are usually multidimentional tables, and they are called DataFrames.
# series are like columns and dataframes is the whole table
# we will now create a dataframe from 2 series.
# Dataframes: it is a 2D data Structure like a 2D array with table including rows and column.
import pandas as pd
data = {"cal":[420, 652, 320 ], "duration":[50,40,30]} 
df = pd.DataFrame(data)
print(df)

# Locate row: pandas use the loc attribute to return one or more specified row.
import pandas as pd
data = {"cal": [420,652, 320], "dur":[50,40,30]}
df = pd.DataFrame(data)
print(df.loc[0])

# example of returning row 0 and 1
import pandas as pd
data = {"cal":[420,652,320], "dur":[50,40,30]}
df = pd.DataFrame(data)
print(df.loc[[0,1]])

# named Index: with the index arg, you can name your own index.
import pandas as pd
data = {"cal":[420,652,320], "dur":[50,40,30]}
df = pd.DataFrame(data,index=["day1","day2","day3"])
print(df) 

# locate the named index
import pandas as pd
data = {"cal":[420,652,320], "dur":[50,40,30]}
df = pd.DataFrame(data,index=["day1","day2","day3"])
print(df.loc["day2"]) 

# output in a dataframe
import pandas as pd
data = {"cal":[420,652,320], "dur":[50,40,30]}
df = pd.DataFrame(data,index=["day1","day2","day3"])
print(df.loc[["day2","day3"]]) 