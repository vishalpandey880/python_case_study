from employee_class import Employee, PerformanceVisualizer
from performance_utils import update_message

pv = PerformanceVisualizer()

@update_message
def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    role = input("Enter Role: ")
    target = int(input("Enter Monthly Target: "))
    completed = int(input("Enter Completed Tasks: "))
    rating = int(input("Enter Rating (1-5): "))

    emp = Employee(emp_id, name, dept, role, target, completed, rating)
    pv.add_employee(emp)

@update_message
def update_employee():
    emp_id = input("Enter Employee ID: ")
    target = int(input("Enter New Target: "))
    completed = int(input("Enter Completed Tasks: "))
    rating = int(input("Enter Rating (1-5): "))
    pv.update_employee(emp_id, target, completed, rating)

@update_message
def remove_employee():
    emp_id = input("Enter Employee ID: ")
    pv.remove_employee(emp_id)

def menu():
    while True:
        print("""
1. Add Employee
2. Update Employee Metrics
3. Remove Employee
4. View Employees
5. Generate Charts
6. Exit
""")
        choice = input("Enter choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            update_employee()
        elif choice == "3":
            remove_employee()
        elif choice == "4":
            pv.show_employees()
        elif choice == "5":
            pv.generate_charts()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

menu()

