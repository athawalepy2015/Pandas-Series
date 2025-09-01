# A Pandas Series is like a column in a table. It is 1D array which holds data of any type.
# Here we will create a simple pandas series
 
import pandas as pd

list1 = [1, 30, 55]
list2 = pd.Series(list1)
print(list2)

# labeling - label can be used to access a specified values
import pandas as pd
list1 = [1, 30, 55]
list2 = pd.Series(list1)
print(list2[0])

# with Create label you can create your own name labels:
import pandas as pd
list1 = [1, 30, 55]
list2 = pd.Series(list1,index=["x","y","z"])
print(list2)

# labeling - label can be used to access a specified value.(after creating own label)
import pandas as pd
list1 = [1, 30, 55]
list2 = pd.Series(list1,index=["x","y","z"])
print(list2["z"])

# you can also use a key or value object like a dictionary, when creating a series.
# here we will create a simple pandas series from a dictionary.
import pandas as pd
cal = {"day1": 420, "day2": 520, "day3" : 320}
result = pd.Series(cal)
print(result)

# now we will create a series using only data from day1 and day2.
import pandas as pd
cal = {"day1": 420, "day2": 520, "day3" : 320}
result = pd.Series(cal, index=["day1", "day2"])
print(result)
