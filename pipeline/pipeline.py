import sys
import pandas as pd

#prints all of the system arguments passed when command runs
print('arguments', sys.argv)

# var month that is set to the first system arguement passed in 
# you can cast the type which would be integer in this case
month = int (sys.argv[1])

# dataframe 
df = pd.DataFrame({"day": [1, 2], "number_of_passengers":[3,4]})
df['month']= month
print(df.head())
#converst the creeated dataframe into parquet and calls names it the following 
df.to_parquet(f"output_{month}.parquet")

# allows passing parameters to the pipeline
print(f'hello pipeline, month={month}')