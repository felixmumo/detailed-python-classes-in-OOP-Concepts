#inheritance class
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print("Car Information:")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity):
        super().__init__(make, model, year)  # Call the parent class constructor
        self.battery_capacity = battery_capacity

    def display_battery_info(self):
        print(f"Battery Capacity: {self.battery_capacity} kWh")
# Example usage
my_electric_car = ElectricCar("Tesla", "Model S", 2022, 100)
my_electric_car.display_info()  # Inherited method from Car class
my_electric_car.display_battery_info()  # Method from ElectricCar class
