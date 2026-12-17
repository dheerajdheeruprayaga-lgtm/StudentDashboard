import pandas as pd
# Create employee dataset
data = {
    "Emp Name": ["101", "102", "103", "104", "105"],
    "EmpName": ["dheeraj", "abhi", "pavan", "Vishal", "sai kiran"],
    "Salary": [45000, 35000, 28000, 19000, 21000]
}
# Convert into DataFrame
df = pd.DataFrame(data)
#display dataset
print(df)
# Save dataset into CSV file
df.to_csv( path_or_buf="emp.csv", index=False)
print("Dataset created successfully!")
#Add new Record with missing values
#Read existing employee dataset
df = pd.read_csv("emp.csv")
#Add a new employee record with missing salary
new_record={
    "EmpID":106,
    "EmpName":"purnima",
    "Salary":None #None represent a missing value in python
}
#Add new record to DataFrame
df.loc[len(df)] = new_record
# Save updated dataset
df.to_csv(path_or_buf="emp.csv", index=False)
#Display updated dataset
print(df)
print("New employee record added successfully!")
print(df.isnull().sum())
#Fill the missing values using fillna()
#Read existng employee dataset
df=pd.read_csv("employees.csv")
#Fill missing salary with 27000
df["Salary"] = df["Salary"].fillna(27000)
# Save updated dataset
df.to_csv(path_or_buf="emp.csv", index=False)
# Display updated dataset
print("\nAfter filling missing values:")
print(df)
print("\nMissing values filled Successfully!")