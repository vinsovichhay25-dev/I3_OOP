class Student:
    def __init__(self, student_name, student_id):
        self.student_name = student_name
        self.student_id = student_id

    def __str__(self):
        return f"{self.student_name} (ID: {self.student_id})"


class Teacher:
    def __init__(self, teacher_name, teacher_id):
        self.teacher_name = teacher_name
        self.teacher_id = teacher_id

    def __str__(self):
        return f"{self.teacher_name} (ID: {self.teacher_id})"


class Course:
    def __init__(self, course_name, course_code, teacher=None):
        self.course_name = course_name
        self.course_code = course_code
        # Association: Course uses a Teacher
        self.teacher = teacher
        # Aggregation: Course contains Students
        self.students = []

    def assign_teacher(self, teacher):
        # Association: Link Teacher to Course
        self.teacher = teacher

    def enroll_student(self, student):
        if student not in self.students:
            # Aggregation: Add Student to Course
            self.students.append(student)

    def show_course_information(self):
        print("==== Course Information ====")
        print(f"Course: {self.course_name} ({self.course_code})")
        print(f"Teacher: {self.teacher if self.teacher else 'Not assigned'}")

        if not self.students:
            print("Students: None")
        else:
            print("Students:")
            for student in self.students:
                print(f"  - {student}")


class University:
    def __init__(self, name):
        self.name = name
        # Aggregation: University contains Courses
        self.courses = []

    def add_course(self, course):
        if course not in self.courses:
            # Aggregation: Add Course to University
            self.courses.append(course)

    def show_all_courses(self):
        print(f"\n===== {self.name} =====")
        for course in self.courses:
            course.show_course_information()


# Test data
t1 = Teacher("Sokha Chan", "T001")
s1 = Student("Bopha Lim", "S101")
s2 = Student("Vichea Keo", "S102")

c1 = Course("Object-Oriented Programming", "CS201")

# Association: Teacher teaches Course
c1.assign_teacher(t1)

# Aggregation: Students enroll in Course
c1.enroll_student(s1)
c1.enroll_student(s2)

uni = University("Institute of Technology of Cambodia")

# Aggregation: University manages Course
uni.add_course(c1)
uni.show_all_courses()
