# Parent class
class Device:
    def init(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (Inheritance from Device)
class Smartphone(Device):
    def init(self, brand, model, storage, camera):
        super().init(brand, model)   # call parent constructor
        self.storage = storage
        self.__camera = camera   # encapsulated (private)

    # Getter for camera (Encapsulation)
    def get_camera(self):
        return self.__camera

    # Setter for camera (Encapsulation)
    def set_camera(self, new_camera):
        self.__camera = new_camera

    def take_photo(self):
        print(f"📸 Taking a photo with {self.__camera}MP camera")

    def phone_info(self):
        return f"{self.device_info()} | {self.storage}GB Storage | {self.__camera}MP Camera"


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", 256, 48)
phone2 = Smartphone("Samsung", "Galaxy S24", 512, 200)

print(phone1.phone_info())
phone1.take_photo()

print(phone2.phone_info())
phone2.take_photo()


# Polymorphism through method overriding
class Animal:
    def move(self):
        pass   # abstract behavior placeholder


class Dog(Animal):
    def move(self):
        print("🐕 The dog runs on four legs.")


class Bird(Animal):
    def move(self):
        print("🐦 The bird flies in the sky.")


class Fish(Animal):
    def move(self):
        print("🐟 The fish swims in the water.")


# Demonstrating Polymorphism
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()