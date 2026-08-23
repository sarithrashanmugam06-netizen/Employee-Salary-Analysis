import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [
        "Arun", "Priya", "Rahul", "Meena", "John",
        "Sara", "Kumar", "Divya", "Vijay", "Anu",
        "Ravi", "Sneha"
    ],

    "Department": [
        "IT", "HR", "IT", "HR", "IT",
        "Sales", "Sales", "IT", "HR", "Sales",
        "IT", "Sales"
    ],

    "Age": [
        24, 28, 30, 26, 35,
        29, 32, 25, 31, 27,
        34, 30
    ],

    "Salary": [
        45000, 40000, 60000, 50000, 75000,
        55000, 65000, 48000, 52000, 47000,
        70000, 58000
    ],

    "Experience": [
        2, 3, 5, 4, 7,
        6, 8, 3, 6, 2,
        9, 5
    ]
}

df = pd.DataFrame(data)


#Data Analysis steps
df.describe()


df.groupby("Department")["Salary"].mean() 
df.groupby("Department")["Salary"].max()
df.groupby("Department")["Salary"].min()
df.groupby("Department")["Experience"].mean()
df.groupby("Department")["Name"].count()

#Who has the highest salary
df.loc[df["Salary"].idxmax()]

#Who has the most experience
df.loc[df["Experience"].idxmax()]


#Bar plot
avg_salary = df.groupby("Department")["Salary"].mean()
print(avg_salary)


colors = ["red", "orange", "blue"]

plt.bar(avg_salary.index, avg_salary.values, color = colors)
plt.title('Department Avgerage Salary')
plt.xlabel("Department")
plt.ylabel("Salary")
plt.show()

#Scatter plot
plt.scatter(df["Experience"], df["Salary"], color="blue")
plt.title("Experience based Salary")
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.grid()
plt.show()

#histogram
plt.hist(df["Salary"], color = "skyblue")
plt.title("Salary distibution")

plt.show()
