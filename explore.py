"""
ISM2411 Lab 13 - First DataFrame - Retail Sales Explorer
Francisco Sanchez Brochini
Run with: python explore.py

Self-Assessment

1. Boolean masking will check each row to see if it meets a condition (for example:
   region == 'South') and then will return True/False for that row. Only the True rows
   are then returned, similar to filtering a column in Excel.

2. df["revenue"] returns a Series (single column). df[["revenue"]] returns a DataFrame
   (could also be described as a table) but with just one column. It is important to
   recognize when a DataFrame is required (for example: subsetting multiple columns,
   joining DataFrames, or outputting with column headings) and when a Series is needed
   (for example: performing mathematical operations such as .mean()).

3. Above all, pandas is highly reproducible. Once I define a process, it will perform it
   in an identical manner whether there are 5,000 or 5 million rows of data. There is
   therefore no need to manually navigate and re-apply filters and formulas each time
   the data is updated.
"""

import pandas as pd

# Exercise 1: Load it
df = pd.read_csv('data/retail_sales.csv')
print("Exercise 1: Load it")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
print()

# Exercise 2: Filter by region
south = df[df['region'] == 'South']
print("Exercise 2: Filter by region")
print(len(south))
print(south.head())
print()

# Exercise 3: Top 5 by revenue
top5 = df.sort_values('revenue', ascending=False).head(5)
print("Exercise 3: Top 5 by revenue")
print(top5)
print()

# Exercise 4: Two-condition filter
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("Exercise 4: Two-condition filter")
print(len(big_south))
print(big_south.head())
print()

# Exercise 5: A new column
df['per_unit'] = df['revenue'] / df['quantity']
print("Exercise 5: A new column")
print(df.head())
print(df['per_unit'].mean())
print()

# Exercise 6: Unique values
print("Exercise 6: Unique values")
print(df['region'].unique())
print(df['region'].value_counts())
print()

# Exercise 7: Select columns
subset = df[['region', 'product', 'revenue']]
print("Exercise 7: Select columns")
print(subset.shape)
print()

# Exercise 8: Save
df.to_csv('data/explored.csv', index=False)
print("Exercise 8: Save")
print("Saved data/explored.csv")
