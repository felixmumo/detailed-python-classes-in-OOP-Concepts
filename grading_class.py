#grading class
class Grading:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def grade(self):
        if self.score >= 90:
            return 'A'
        elif self.score >= 80:
            return 'B'
        elif self.score >= 70:
            return 'C'
        elif self.score >= 60:
            return 'D'
        else:
            return 'F'
# Example usage capture user input for name and score
name = input("Enter student's name: ")
score = float(input("Enter student's score: "))
# Create an instance of Grading class
student = Grading(name, score)
# Display the grade
print("Student Name:", student.name)
print("Student Score:", student.score)
print("Student Grade:", student.grade())