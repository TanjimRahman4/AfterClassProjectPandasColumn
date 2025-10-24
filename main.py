import pandas as pd

# Step 1: Create a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Emma'],
    'Age': [25, 30, None, 35, None],
    'Salary': [500, None, 800, None, 1000],
    'Role': ['Manager', None, 'Analyst', 'Developer', None]
}

# Step 2: Create a DataFrame
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df, "\n")

# Step 3: Print initial 2 and last 2 values
print("First 2 rows:")
print(df.head(2), "\n")

print("Last 2 rows:")
print(df.tail(2), "\n")

# Step 4: Check total number of null values
print("Total number of null values in each column:")
print(df.isnull().sum(), "\n")

# Step 5: Print detailed info of DataFrame
print("Detailed DataFrame Info:")
print(df.info(), "\n")

# Step 6: Drop all rows with null values
df_drop_rows = df.dropna()
print("DataFrame after dropping rows with null values:")
print(df_drop_rows, "\n")

# Step 7: Drop all columns with null values
df_drop_cols = df.dropna(axis=1)
print("DataFrame after dropping columns with null values:")
print(df_drop_cols, "\n")

# Step 8: Fill null values in 'Salary' column with 300
df['Salary'] = df['Salary'].fillna(300)
print("After filling null 'Salary' values with 300:")
print(df, "\n")

# Step 9: Fill null values in 'Role' column with 'CEO'
df['Role'] = df['Role'].fillna('CEO')
print("After filling null 'Role' values with 'CEO':")
print(df)