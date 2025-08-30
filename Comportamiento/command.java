
interface Command {
    void execute();
}

class Light {
    public void turnOn() {
        System.out.println("La luz está encendida");
    }

    public void turnOff() {
        System.out.println("La luz está apagada");
    }
}

class TurnOnLightCommand implements Command {
    private Light light;

    public TurnOnLightCommand(Light light) {
        this.light = light;
    }

    @Override
    public void execute() {
        light.turnOn();
    }
}

class TurnOffLightCommand implements Command {
    private Light light;

    public TurnOffLightCommand(Light light) {
        this.light = light;
    }

    @Override
    public void execute() {
        light.turnOff();
    }
}

class RemoteControl {
    private Command command;

    public void setCommand(Command command) {
        this.command = command;
    }

    public void pressButton() {
        command.execute(); 
    }
}

public class Main {
    public static void main(String[] args) {
        Light light = new Light();
        
        Command turnOn = new TurnOnLightCommand(light);
        Command turnOff = new TurnOffLightCommand(light);
        
        RemoteControl remote = new RemoteControl();
        
        remote.setCommand(turnOn);
        remote.pressButton();  // La luz está encendida

        remote.setCommand(turnOff);
        remote.pressButton();  // La luz está apagada
    }
}
