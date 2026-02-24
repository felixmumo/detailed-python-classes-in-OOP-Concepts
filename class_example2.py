#hello world class
class HelloWorld:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"
# Example usage
s=HelloWorld("Alice")
s1=HelloWorld("Bob")
s2=HelloWorld("Charlie")
#class instances output
print(s.greet())
print(s1.greet())
print(s2.greet())