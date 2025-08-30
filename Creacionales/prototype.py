import copy

class Prototype:
    def clone(self):
        pass

class Car(Prototype):
    def __init__(self, model, color):
        self.model = model
        self.color = color

    def clone(self):
        return copy.deepcopy(self)

    def show_details(self):
        print(f"Modelo: {self.model}, Color: {self.color}")


car1 = Car("Toyota", "Rojo")
car2 = car1.clone()

car1.show_details()  # Modelo: Toyota, Color: Rojo
car2.show_details()  # Modelo: Toyota, Color: Rojo
