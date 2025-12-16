import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt

class Employee:
    def __init__(self, emp_id, name, dept, role, target, completed, rating):
        self.emp_id = emp_id
        self.name = name
        self.department = dept
        self.role = role
        self.target = target
        self.completed = completed
        self.rating = rating

    def update_metrics(self, target, completed, rating):
        self.target = target
        self.completed = completed
        self.rating = rating

    def display(self):
        return [self.emp_id, self.name, self.department, self.role,
                self.target, self.completed, self.rating]


class PerformanceVisualizer:
    def __init__(self, file="employee_data.csv"):
        self.file = file
        self.columns = ["ID", "Name", "Department", "Role",
                        "Target", "Completed", "Rating"]
        self.load_data()

    def load_data(self):
        if os.path.exists(self.file):
            self.df = pd.read_csv(self.file)
        else:
            self.df = pd.DataFrame(columns=self.columns)

    def save_data(self):
        self.df.to_csv(self.file, index=False)

    def log(self, message):
        with open("employee_log.txt", "a") as f:
            f.write(f"{datetime.now()} - {message}\n")

    def add_employee(self, emp):
        if emp.emp_id in self.df["ID"].values:
            print("Employee already exists!")
            return
        self.df.loc[len(self.df)] = emp.display()
        self.save_data()
        self.log(f"Added employee {emp.emp_id}")
        print("Employee added successfully!")

    def remove_employee(self, emp_id):
        self.df = self.df[self.df["ID"] != emp_id]
        self.save_data()
        self.log(f"Removed employee {emp_id}")
        print("Employee removed successfully!")

    def update_employee(self, emp_id, target, completed, rating):
        self.df.loc[self.df["ID"] == emp_id,
                    ["Target", "Completed", "Rating"]] = [target, completed, rating]
        self.save_data()
        self.log(f"Updated employee {emp_id}")
        print("Employee updated successfully!")

    def show_employees(self):
        print("\nEmployee Performance Data:\n")
        print(self.df.to_string(index=False))

    def generate_charts(self):
        # Bar Chart
        plt.figure()
        plt.bar(self.df["Name"], self.df["Completed"])
        plt.title("Tasks Completed per Employee")
        plt.xticks(rotation=45)
        plt.show()

        # Pie Chart
        dept_data = self.df.groupby("Department")["Completed"].sum()
        plt.figure()
        plt.pie(dept_data, labels=dept_data.index, autopct="%1.1f%%")
        plt.title("Department Contribution")
        plt.show()

        # Line Chart
        plt.figure()
        plt.plot(self.df["Name"], self.df["Rating"], marker="o")
        plt.title("Employee Rating Trend")
        plt.xticks(rotation=45)
        plt.show()

        # Histogram
        plt.figure()
        plt.hist(self.df["Rating"], bins=5)
        plt.title("Rating Distribution")
        plt.show()