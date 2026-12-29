class Student:
    def __init__(self, name, student_id, grades) -> None:
        # 1. Name must be a non-empty string
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")

        # 2. Student ID must be a positive integer (and not True/False)
        if not isinstance(student_id, int) or isinstance(student_id, bool):
            raise TypeError("Student ID must be an integer.")
        if student_id <= 0:
            raise ValueError("Student ID must be positive.")

        # 3. Grades must be a list of numbers between 0 and 100
        if not isinstance(grades, list):
            raise TypeError("Grades must be a list.")
        
        
        for grade in grades:
            if not isinstance(grade, (int, float)) or isinstance(grade, bool):
                raise TypeError("Every grade must be a number.")
            
            if not (0 <= grade <= 100):
                raise ValueError("Grades must be between 0 and 100.")

        self.name = name.strip()
        self.student_id = student_id
        self.grades = grades

    def __str__(self) -> str:
        return f"Name: {self.name}, ID: {self.student_id}, Grades: {self.grades}"

    def __len__(self) -> int:
        return len(self.grades)

    def __repr__(self) -> str:
        return f"Student({self.name!r}, {self.student_id}, {self.grades})"

    def get_average(self) -> float:
        if len(self.grades) == 0:
            return 0
        
        return sum(self.grades) / len(self.grades)


s1 = Student("Alice", 101, [85, 90, 78])
print(s1)
print(len(s1))
print(round(s1.get_average(), 2))
print(repr(s1))

# Examples that will now get caught automatically:
# Student("   ", 101, [90])        -> ValueError (blank name)
# Student("Bob", -5, [90])         -> ValueError (negative ID)
# Student("Bob", 102, "90, 80")    -> TypeError  (not a list)
# Student("Bob", 102, [95, 150])   -> ValueError (grade above 100)
