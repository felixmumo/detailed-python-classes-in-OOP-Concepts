#class variables
class Employee:
    company = "NIBS Technical College" #class variable
    def __init__(self, name, age):
        self.name = name
        self.age = age
# Example usage
emp1 = Employee("Alice", 30)
emp2 = Employee("Bob", 25)
emp3 = Employee("Charlie", 35)
# Accessing class variable
print(emp1.name, emp1.age, emp1.company)
print(emp2.name, emp2.age, emp2.company)
print(emp3.name, emp3.age, emp3.company)
