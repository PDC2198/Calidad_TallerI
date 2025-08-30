public interface Prototype {
    Prototype clone();
}

public class Car implements Prototype {
    private String model;
    private String color;

    public Car(String model, String color) {
        this.model = model;
        this.color = color;
    }

    @Override
    public Prototype clone() {
        return new Car(this.model, this.color);
    }

    public void showDetails() {
        System.out.println("Modelo: " + model + ", Color: " + color);
    }
}

public class Main {
    public static void main(String[] args) {
        Car car1 = new Car("Toyota", "Rojo");
        Car car2 = (Car) car1.clone();
        car1.showDetails();  // Modelo: Toyota, Color: Rojo
        car2.showDetails();  // Modelo: Toyota, Color: Rojo
    }
}
