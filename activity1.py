# Base class
class Smartphone:
    def _init_(self, brand, model, storage):
        self.__brand = brand          # private (encapsulation)
        self.model = model
        self.storage = storage

    def get_brand(self):
        return self.__brand

    def call(self, number):
        print(f"{self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.get_brand()}, Model: {self.model}, Storage: {self.storage}GB")


# Child class (Inheritance)
class SmartPhonePro(Smartphone):
    def _init_(self, brand, model, storage, camera_quality):
        super()._init_(brand, model, storage)
        self.camera_quality = camera_quality

    # Polymorphism: overriding info()
    def info(self):
        print(f"Pro Edition -> {self.get_brand()} {self.model} with {self.storage}GB and {self.camera_quality}MP camera")
        

# Objects
phone1 = Smartphone("Samsung", "A52", 128)
phone2 = SmartPhonePro("Apple", "iPhone 14", 256, 48)

phone1.info()
phone2.info()
phone2.call("0712345678")