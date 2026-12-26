class Employee:
    def __init__(self, employee_name, employee_id, salary):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary

    def __str__(self):
        return f"{self.employee_name} - ID({self.employee_id}) - ${self.salary:.2f}"


class Department:
    def __init__(self, department_name):
        self.department_name = department_name
        # Aggregation: Department holds multiple Employees
        self.employees = []

    def add_employee(self, employee):
        if employee not in self.employees:
            # Aggregation: Add existing Employee to Department
            self.employees.append(employee)
        else:
            print(f"{employee.employee_name} already exists in {self.department_name}!")

    def remove_employee(self, employee):
        if not self.employees:
            print("No employees in the department.")
            return

        if employee not in self.employees:
            print(f"Employee {employee.employee_name} is not in this department.")
            return

        # Object Management: Remove Employee from Department
        self.employees.remove(employee)

    def calculate_total_salary(self):
        # Object Management: Aggregate salary across managed Employees
        return sum(emp.salary for emp in self.employees)

    def find_employee(self, employee_id):
        # Object Management: Search managed Employees by ID
        for emp in self.employees:
            if emp.employee_id == employee_id:
                return emp
        return None

    def show_department_info(self):
        print(f"--- {self.department_name} Department ---")
        if not self.employees:
            print("  No employees.")
        else:
            for emp in self.employees:
                print(f"  - {emp}")
        print(f"  Total Salary: ${self.calculate_total_salary():.2f}")


class Company:
    def __init__(self, name):
        self.name = name
        # Aggregation: Company holds multiple Departments
        self.departments = []

    def add_department(self, department):
        if department not in self.departments:
            # Aggregation: Add existing Department to Company
            self.departments.append(department)

    def remove_department(self, department):
        if department in self.departments:
            # Object Management: Remove Department from Company
            self.departments.remove(department)

    def show_company_info(self):
        print(f"\n===== {self.name} =====")
        if not self.departments:
            print("No departments available.")
        else:
            for dept in self.departments:
                dept.show_department_info()


# Test data
e1 = Employee("Bopha Lim", "E01", 1200)
e2 = Employee("Vichea Keo", "E02", 1500)
e3 = Employee("Nita Phan", "E03", 1100)

it_dept = Department("IT")
hr_dept = Department("HR")

# Aggregation: Add Employees to Departments
it_dept.add_employee(e1)
it_dept.add_employee(e2)
hr_dept.add_employee(e3)

company = Company("TechCambodia")

# Aggregation: Add Departments to Company
company.add_department(it_dept)
company.add_department(hr_dept)

company.show_company_info()

# Object Management: Find and remove an Employee
found = it_dept.find_employee("E02")
print(f"\nFound: {found}")

it_dept.remove_employee(e1)
company.show_company_info()
