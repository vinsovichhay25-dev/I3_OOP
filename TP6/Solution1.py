import math

class Employee:
    """Store an employee's name, position, and salary."""

    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.set_salary(salary)

    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        """Update the salary only if it is finite and non-negative."""
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise TypeError("Salary must be an integer or a float.")

        if isinstance(salary, float) and not math.isfinite(salary):
            raise ValueError("Salary must be finite.")

        if salary < 0:
            raise ValueError("Salary cannot be negative.")

        self.__salary = salary

    def display_info(self):
        print(self)

    def __str__(self):
        return (
            f"Employee Name: {self.__name}\n"
            f"Position: {self.__position}\n"
            f"Salary: {self.__salary}"
        )


if __name__ == "__main__":
    employee1 = Employee("Visal", "Lecturer", 800)
    employee2 = Employee("Dara", "Developer", 1000)
    employee3 = Employee("Lina", "Data Analyst", 900)

    employee1.display_info()
    print()

    employee2.display_info()
    print()

    employee3.display_info()

    employee1.set_salary(950)
    print(f"\nVisal's updated salary is {employee1.get_salary()}.")

    try:
        employee1.set_salary(-100)
    except ValueError as error:
        print(error)
        print(f"Visal's salary is still {employee1.get_salary()}.")
