import json
from pathlib import Path

FILE_NAME = Path("employees.json")


class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "salary": self.salary
        }


class EmployeeManagementSystem:

    def __init__(self):
        self.employees = self.load_employees()

    def load_employees(self):
        if FILE_NAME.exists():
            with FILE_NAME.open("r") as file:
                return json.load(file)
        return []

    def save_employees(self):
        with FILE_NAME.open("w") as file:
            json.dump(self.employees, file, indent=4)

    def add_employee(self):
        emp_id = input("Enter Employee ID: ")

        if any(emp["emp_id"] == emp_id for emp in self.employees):
            print("Employee ID already exists!")
            return

        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")

        try:
            salary = float(input("Enter Salary: "))
            if salary < 0:
                print("Salary cannot be negative.")
                return
        except ValueError:
            print("Enter a valid salary.")
            return

        employee = Employee(emp_id, name, department, salary)
        self.employees.append(employee.to_dict())
        self.save_employees()

        print("Employee added successfully!")

    def view_employees(self):
        if not self.employees:
            print("No employee records found.")
            return

        for emp in self.employees:
            print("\n-------------------------")
            print("ID:", emp["emp_id"])
            print("Name:", emp["name"])
            print("Department:", emp["department"])
            print("Salary:", emp["salary"])

    def search_employee(self):
        emp_id = input("Enter Employee ID to search: ")

        for emp in self.employees:
            if emp["emp_id"] == emp_id:
                print("\nEmployee Found!")
                print(emp)
                return

        print("Employee not found.")

    def delete_employee(self):
        emp_id = input("Enter Employee ID to delete: ")

        for emp in self.employees:
            if emp["emp_id"] == emp_id:
                self.employees.remove(emp)
                self.save_employees()
                print("Employee deleted successfully!")
                return

        print("Employee not found.")

    def run(self):
        while True:
            print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
            print("1. Add Employee")
            print("2. View Employees")
            print("3. Search Employee")
            print("4. Delete Employee")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.view_employees()
            elif choice == "3":
                self.search_employee()
            elif choice == "4":
                self.delete_employee()
            elif choice == "5":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    system = EmployeeManagementSystem()
    system.run()
