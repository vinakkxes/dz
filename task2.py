class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
    
    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def is_excellent(self):
        return self.get_average() >= 4.5

# Пример использования
student = Student("Иван", "Петров")
student.add_grade(5)
student.add_grade(4)
student.add_grade(5)
print(student.get_average())
print(student.is_excellent())
