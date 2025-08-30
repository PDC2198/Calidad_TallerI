class Coffee:
    def cost(self):
        return 5.0  

class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        self._coffee = coffee

    def cost(self):
        return self._coffee.cost()  

class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 2.0 

class SugarDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 1.0  

coffee = Coffee()  

coffee = MilkDecorator(coffee)
coffee = SugarDecorator(coffee)

print("Costo del café con leche y azúcar:", coffee.cost())
