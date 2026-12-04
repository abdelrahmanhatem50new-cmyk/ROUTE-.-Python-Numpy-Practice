
import pandas as pd

# 1. Load the data
df = pd.read_csv("company_data.csv")

print(df.head(10))
print(df.dtypes)
print(df.isnull().sum())


# 2. Fill missing values
median_salary = df["Salary"].median()

df["Salary"] = df["Salary"].fillna(median_salary)
df["Bonus"] = df["Bonus"].fillna(0)


# 3. Split employee names
df["First_Name"] = df["Employee_Name"].str.split().str[0]
df["Last_Name"] = df["Employee_Name"].str.split().str[1]

df = df.drop("Employee_Name", axis=1)


# 4. Get Senior IT employees
Senior_IT = df[
    (df["Department"] == "IT") &
    (df["Experience"] > 8)
]

print(Senior_IT)


# 5. Add performance level
def get_level(score):

    if score > 80:
        return "High"

    elif score >= 50:
        return "Medium"

    else:
        return "Low"


df["Performance_Level"] = df["Evaluation_Score"].apply(get_level)


# 6. Calculate salary and average score for each department
total_salary = df.groupby("Department")["Salary"].sum()

average_score = df.groupby("Department")["Evaluation_Score"].mean()

print(total_salary)
print(average_score)


# 7. Get the top 5 employees
top5 = df.sort_values("Salary", ascending=False).head(5)

print(top5[["First_Name", "Last_Name", "Salary"]])


# 8. Increase Sales salaries by 10%
df.loc[df["Department"] == "Sales", "Salary"] = (
    df.loc[df["Department"] == "Sales", "Salary"] * 1.1
)


# 9. Save the final data
df.to_csv("final_employee_report.csv", index=False)

print("Done!")
