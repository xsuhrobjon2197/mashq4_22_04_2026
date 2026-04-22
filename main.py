#4-m
class Carfuel:
    def __init__(self, model, fuel):
        self.model = model
        self.fuel = fuel

    def drive(self, km):
        if km == self.fuel:
            print("fuel kamayadi")
        else:
            print("fuel oshdi")

    def refuel(self, amount):
        print(f"10km yurildi, yoqilg'i {self.fuel}")


u1 = Carfuel("Bmw", 70)
u1.refuel(60)
