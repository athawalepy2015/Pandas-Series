# load the data from the csv file into dataframe i.e data.csv
import pandas as pd
fileload = pd.read_csv('data.csv')
print(fileload)

# load the data from the csv file into dataframe i.e GaN2024.csv
import pandas as pd
fileload = pd.read_csv('GaN2024.csv')
print(fileload)

# read csv files: (comma separated files) It is the simplest way to store the big and biggest data sets.
# csv file contains plain text.
# loading the csv into a dataframe with to_string()
# for importing use single inverted comma
import pandas as pd
df = pd.read_csv('data.csv')
# .to_string() used to print the complete data
print(df.to_string())

# loading the csv into a dataframe without to_string()
import pandas as pd
df = pd.read_csv('data.csv')
print(df)

# max_rows: you can check your systems maximum rows with:
import pandas as pd
#df = pd.read_csv('data.csv')
print(pd.options.display.max_rows)

# yes, we can increase the maximum number of rows to display the entire dataframe.
# Used in "HACKING TECHNIQUE"
import pandas as pd
pd.options.display.max_rows = 9999
df = pd. read_csv('data.csv')
