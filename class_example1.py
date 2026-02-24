#class Cars:
class Cars:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
    
       # print(f"Car: {self.year} {self.make} {self.model}")
        print("car information displayed successfully!",self.make,self.model,self.year)
# Example usage
car1 = Cars("Toyota", "Camry", 2020)
car2 = Cars("Honda", "Civic", 2019)
car3 = Cars("Ford", "Mustang", 2021)
# Displaying car information
car1.display_info()
car2.display_info() 
car3.display_info()
