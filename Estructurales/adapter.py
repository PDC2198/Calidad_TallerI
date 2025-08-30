
class LegacySystem:
    def old_method(self):
        print("Método del sistema antiguo")

class ModernSystem:
    def new_method(self):
        pass

class Adapter(ModernSystem):
    def __init__(self, legacy_system):
        self.legacy_system = legacy_system

    def new_method(self):
        self.legacy_system.old_method() 

legacy_system = LegacySystem()

modern_system = Adapter(legacy_system)

modern_system.new_method()
