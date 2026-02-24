#density class
class Density:
    def __init__(self, mass, volume):
        self.mass = mass
        self.volume = volume

    def calculate_density(self):
        if self.volume != 0:
            return self.mass / self.volume
        else:
            return "Volume cannot be zero."
# Example usage
density1 = Density(10, 2)
density2 = Density(15, 3)
density3 = Density(20, 0)  # This will demonstrate the zero volume case
# Calculating and displaying density
print("Density 1:", density1.calculate_density())
print("Density 2:", density2.calculate_density())
print("Density 3:", density3.calculate_density())