class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def drive(self):
        print(f"{self.brand} drives {self.speed}")

c1 = Car("BMW", "4")
c1.drive()
