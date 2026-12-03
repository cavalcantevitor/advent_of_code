import pandas as pd

df = pd.read_csv("day_01/input.txt",
                 sep='\t',
                 header=None)

# Top 3
print("Top 3")
print(df.value_counts().head(3))