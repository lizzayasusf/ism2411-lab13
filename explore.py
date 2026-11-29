#Self-Assessment
#1. A boolean filter checks whether each row meets a condition and returns only the rows that match that condition.
#2. df['revenue'] returns a Series (one column) and df[['revenue']] returns a DataFrame (still one column, but in DataFrame form).
# The distinction matters when a method requires a DataFrame instead of a Series or when selecting multiple columns.
#3. I would say the biggest advantage of pandas over Excel is that it can automate data analysis with code, making it much faster 
# and easier to repeat tasks on large datasets.

# --- Exercise 1 ---
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# --- Exercise 3 ---
top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)

# --- Exercise 4 ---
big_south = df[
    (df['region'] == 'South') &
    (df['revenue'] > 1000)
]

print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())

print(df['per_unit'].mean())

# --- Exercise 6 ---
print(df['region'].unique())

print(df['region'].value_counts())

# --- Exercise 7 ---
subset = df[['region', 'product', 'revenue']]

print(subset.shape)

# --- Exercise 8 ---
df.to_csv('data/explored.csv', index=False)