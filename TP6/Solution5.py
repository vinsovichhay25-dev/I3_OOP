class Course:
    """Manage the student list for one course."""

    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    def add_student(self, name):
        """Trim spaces and reject blank or duplicate names."""
        if not isinstance(name, str):
            raise TypeError("Student name must be a string.")
        name = name.strip()
        if not name:
            raise ValueError("Student name cannot be empty.")
        if name in self.__students:
            raise ValueError(f"{name} is already registered.")
        self.__students.append(name)

    def remove_student(self, name):
        if not isinstance(name, str):
            raise TypeError("Student name must be a string.")
        name = name.strip()
        if name not in self.__students:
            raise ValueError(f"{name} is not registered.")
        self.__students.remove(name)

    def display_students(self):
        print(f"Course: {self.__course_name}")
        print(f"Course Code: {self.__course_code}")
        print("\nRegistered Students:")
        for number, name in enumerate(self.__students, start=1):
            print(f"{number}. {name}")

    def student_count(self):
        return len(self.__students)


if __name__ == "__main__":
    course = Course("Advanced Programming", "APDS-06")
    for name in ("Visal", "Dara", "Sna", "Lina", "Vanna"):
        course.add_student(name)

    course.display_students()
    print(f"\nTotal Students: {course.student_count()}")
