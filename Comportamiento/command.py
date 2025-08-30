class Light:
    def turn_on(self):
        print("La luz está encendida")

    def turn_off(self):
        print("La luz está apagada")

class Command:
    def execute(self):
        pass

class TurnOnLightCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_on()

class TurnOffLightCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_off()

class RemoteControl:
    def __init__(self):
        self.command = None

    def set_command(self, command):
        self.command = command

    def press_button(self):
        self.command.execute()  

light = Light()

turn_on = TurnOnLightCommand(light)
turn_off = TurnOffLightCommand(light)

remote = RemoteControl()

remote.set_command(turn_on)
remote.press_button()  # La luz está encendida

remote.set_command(turn_off)
remote.press_button()  # La luz está apagada
