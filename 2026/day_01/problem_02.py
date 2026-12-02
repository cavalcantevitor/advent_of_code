import pandas as pd

df = pd.read_csv("/home/cavalcantevitor/Documents/Dev/personal_projects/advent_of_code/2026/day_01/input.txt",
                 sep='\t',
                 header=None)

# Bottom 3
print("Bottom 3")
print(df.value_counts().tail(4))