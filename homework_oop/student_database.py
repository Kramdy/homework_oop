# 8) Облік студентів з файлами
#
#    Створіть клас StudentDatabase, який зберігає студентів у файлі.
#    Клас Student:
#    ім'я
#    вік
#    оцінки
#
#    Методи:
#    повернути середню оцінку
#
#    Клас StudentDatabase:
#    додати студента у файл
#    зчитати студентів з файлу
#    знайти студента у файлі
#    Студентів можна взяти тих, що були раніше,
#    у Тетяни має бути 12.
class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    def get_average_grade(self):
        if len(self.grades) == 0:
            return 0

        total = 0
        for grade in self.grades:
            total += grade
        return total / len(self.grades)

    def to_file_string(self):
        grades_text = ",".join([str(grade) for grade in self.grades])
        return f"{self.name};{self.age};{grades_text}\n"

    @staticmethod
    def from_file_string(line):
        parts = line.strip().split(";")
        grades = []

        if len(parts) > 2 and parts[2] != "":
            for value in parts[2].split(","):
                grades.append(int(value))

        return Student(parts[0], int(parts[1]), grades)

    def show_info(self):
        return (
            f"Name: {self.name}, age: {self.age}, "
            f"grades: {self.grades}, average: {self.get_average_grade()}"
        )


class StudentDatabase:
    def __init__(self, file_name):
        self.file_name = file_name

    def add_student_to_file(self, student):
        file = open(self.file_name, "a", encoding="utf-8")
        file.write(student.to_file_string())
        file.close()

    def read_students_from_file(self):
        students = []

        try:
            file = open(self.file_name, "r", encoding="utf-8")
            for line in file:
                if line.strip() != "":
                    students.append(Student.from_file_string(line))
            file.close()
        except FileNotFoundError:
            return []

        return students

    def find_student_in_file(self, student_name):
        students = self.read_students_from_file()

        for student in students:
            if student.name.lower() == student_name.lower():
                return student.show_info()

        return "Student not found."


def demo_student_database():
    print("Task 8:")
    database = StudentDatabase("students_db.txt")

    file = open("students_db.txt", "w", encoding="utf-8")
    file.write("")
    file.close()

    database.add_student_to_file(Student("Alex", 20, [10, 11, 9]))
    database.add_student_to_file(Student("Tetiana", 21, [12, 12, 12]))
    database.add_student_to_file(Student("Oleg", 22, [8, 9, 10]))

    print("All students:")
    students = database.read_students_from_file()
    for student in students:
        print(student.show_info())

    print("\nFind student Tetiana:")
    print(database.find_student_in_file("Tetiana"))
