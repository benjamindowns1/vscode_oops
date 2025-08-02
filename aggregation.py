# aggragation vs composition

# Composition involves defining objects that are composed of other objects
# Initially these two concepts may be seem similar beacause they both involve creating more complex objects
# by referencing objects of other classes
# but thet have a key difference
# aggregation is a "has a " relationship 
# An instance of class B has an instance of class A but they can both exist independently
# if the program removes the instance of class B, the instance of class A can still exist on its own
# 
# 
# Composition
# In composition, a composed object cannot exist without the object that contains it.
# example: let's say that conceptually an Engine instance cannot exist without its Car instance in a given program.
# If we remove the car instance from the program, the engine instance associated to the car should be removed as well
# 


class Vehicle:

    def __init__(self,color, license_plate,is_electric):
        self.color = color
        self.license_plate = license_plate
        self.is_electric = is_electric

    def show_license_plate(self):
        print(self.license_plate)
    
    def show_info(self):
        print("My vehicle: ")
        print(f"Color: {self.color}")
        print(f"License plate: {self.license_plate}")
        print(f"Electric: {self.is_electric}")


class Employee:

    def __init__(self, name, vehicle):
        self.name = name
        self.vehicle = vehicle

    def show_vehicle_info(self):
        self.vehicle.show_info()

vehicle = Vehicle("Blue","123456789", False)

employee = Employee("Juan", vehicle)

print(employee.vehicle.color)
employee.show_vehicle_info()
employee.vehicle.show_license_plate()