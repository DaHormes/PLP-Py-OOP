
# Assignment 1: Class for Smartphone

# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Derived class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery

    def call(self, contact):
        print(f"Calling {contact} from {self.device_info()}...")

    def charge(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        print(f"Battery charged to {self.battery}%")

    def __str__(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"


# Example usage
phone1 = Smartphone("Vivo", "y93c", 128, 80)
phone2 = Smartphone("Tecno", "C10", 256, 50)

print(phone1)
phone1.call("Gideon")
phone1.charge(15)

print(phone2)
