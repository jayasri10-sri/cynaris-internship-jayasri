import pandas as pd

data = {
    "Name": ["Arun", "Bala", "Divya", "Kumar", "Priya"],
    "Age": [22, 24, 21, 25, 23],
    "Department": ["IT", "HR", "IT", "Sales", "HR"],
    "Salary": [25000, 30000, 28000, 35000, 32000]
}
df = pd.DataFrame(data)
print(df)
print("\nFirst 5 rows:")
print(df.head())
print("\nDataset Information:")
df.info()
print("\nStatistical Summary:")
print(df.describe())
print(df["Salary"].mean())
print("Average Salary:", df["Salary"].mean())
print("Maximum Salary:", df["Salary"].max())
print("\nDepartment-wise Employee Count:")
print(df["Department"].value_counts())
print(df["Name"])
print(df[["Name", "Salary"]])
high_salary = df[df["Salary"] > 30000]
print(high_salary)
it_employees = df[df["Department"] == "IT"]
print(it_employees)
print(df[df["Age"] > 22])
data2 = {
    "Name": ["Arun", "Bala", "Divya", "Kumar", "Priya"],
    "Age": [22, None, 21, 25, None],
    "Salary": [25000, 30000, None, 35000, 32000]
}
df2 = pd.DataFrame(data2)
print("\nMissing Values:")
print(df2.isnull())
print("\nMissing Values Count:")
print(df2.isnull().sum())
print("\nFill Missing Age:")
df2["Age"] = df2["Age"].fillna(df2["Age"].mean())
print(df2)
print("\nRemove Rows with Missing Values:")
df_cleaned = df2.dropna()
print(df_cleaned)
print("\nDepartment-wise Average Salary:")
print(df.groupby("Department")["Salary"].mean())
print("\nDepartment-wise Total Salary:")
print(df.groupby("Department")["Salary"].sum())
print("\nDepartment-wise Employee Count:")
print(df.groupby("Department")["Name"].count())
df_cleaned.to_csv("cleaned_data.csv", index=False)
print("Cleaned dataset exported successfully!")