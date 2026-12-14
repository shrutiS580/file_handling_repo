import pandas as pd

# Create a DataFrame
data = {
    "python": [85, 90, 75, 80],
    "dsa": [80, 85, 70, 90],
    "adbms": [90, 80, 85, 75],
    "nt": [75, 90, 80, 85]
}

df = pd.DataFrame(data)

# Add a new column for total marks
df["total"] = df["python"] + df["dsa"] + df["adbms"] + df["nt"]

# Display the DataFrame
print(df)
# rename the column
df.rename(columns={"nt":"net tech"},inplace=True)
print(df)
# delet column
df.drop(columns={"total"},inplace=True)
print(df)
