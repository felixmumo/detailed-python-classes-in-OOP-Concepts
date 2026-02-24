#class capture data for 3 subjects
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
# Example usage
student1 = Student("Alice", 20, "A")
student2 = Student("Bob", 22, "B")
student3 = Student("Charlie", 21, "C")
# Display student information
print("Student Name:", student1.name)
print("Student Age:", student1.age)
print("Student Grade:", student1.grade)
print("Student Name:", student2.name)
print("Student Age:", student2.age)
print("Student Grade:", student2.grade)
print("Student Name:", student3.name)
print("Student Age:", student3.age)
print("Student Grade:", student3.grade)