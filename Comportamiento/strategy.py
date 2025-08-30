class PaymentStrategy:
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        print(f"Pagando {amount} con tarjeta de crédito {self.card_number}")

class PayPalPayment(PaymentStrategy):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        print(f"Pagando {amount} con PayPal, cuenta: {self.email}")

class ShoppingCart:
    def __init__(self):
        self.payment_strategy = None

    def set_payment_strategy(self, payment_strategy):
        self.payment_strategy = payment_strategy

    def checkout(self, amount):
        self.payment_strategy.pay(amount)  # Utiliza la estrategia de pago actual

cart = ShoppingCart()

cart.set_payment_strategy(CreditCardPayment("1234-5678-9876-5432"))
cart.checkout(100)  # Pagando 100 con tarjeta de crédito 1234-5678-9876-5432

cart.set_payment_strategy(PayPalPayment("usuario@example.com"))
cart.checkout(200)  # Pagando 200 con PayPal, cuenta: usuario@example.com
