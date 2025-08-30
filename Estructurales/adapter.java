interface LegacySystem {
    void oldMethod();
}

class LegacySystemImpl implements LegacySystem {
    public void oldMethod() {
        System.out.println("Método del sistema antiguo");
    }
}

interface ModernSystem {
    void newMethod();
}

// Adapter que convierte LegacySystem a ModernSystem
class Adapter implements ModernSystem {
    private LegacySystem legacySystem;

    public Adapter(LegacySystem legacySystem) {
        this.legacySystem = legacySystem;
    }

    @Override
    public void newMethod() {
        legacySystem.oldMethod(); 
    }
}

public class Main {
    public static void main(String[] args) {

        LegacySystem legacySystem = new LegacySystemImpl();

        ModernSystem modernSystem = new Adapter(legacySystem);

        modernSystem.newMethod();
    }
}
