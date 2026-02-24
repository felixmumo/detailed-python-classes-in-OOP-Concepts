#instance variables
class Employee:
    def __init__(self, name, age):
        self.name = name #instance variable
        self.age = age #instance variable
# Example usage
emp1 = Employee("Alice", 30)
emp2 = Employee("Bob", 25)
emp3 = Employee("Charlie", 35)
# Accessing instance variables
print(emp1.name, emp1.age)
print(emp2.name, emp2.age)
print(emp3.name, emp3.age)
