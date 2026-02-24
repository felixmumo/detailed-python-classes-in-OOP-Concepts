#dog inheritance
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display_info(self):
        print("Dog Information:")
        print(f"Name: {self.name}")
        print(f"Breed: {self.breed}")
class Puppy(Dog):
    def __init__(self, name, breed, age):
        super().__init__(name, breed)  # Call the parent class constructor
        self.age = age

    def display_puppy_info(self):
        print(f"Age: {self.age} months")
# Example usage
my_puppy = Puppy("Buddy", "Golden Retriever", 3)
my_puppy.display_info()  # Inherited method from Dog class
my_puppy.display_puppy_info()  # Method from Puppy class
