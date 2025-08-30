class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance

    def show_message(self):
        print("¡Hola, soy un Singleton!")

singleton1 = Singleton()
singleton2 = Singleton()


print(singleton1 is singleton2)  # True

singleton1.show_message()
