class Automovil:
    """Clase que representa un automóvil y sus operaciones básicas."""

    def __init__(self, marca: str, modelo: str, anio: int, velocidad_actual: float = 0.0) -> None:
        # Atributos de instancia
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.velocidad_actual = velocidad_actual
        self.encendido = False

    # Métodos de la clase Automovil
    def encender(self) -> None:
        """Enciende el motor del automóvil si está apagado."""
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} ha sido encendido.")
        else:
            print(f"El {self.marca} {self.modelo} ya se encontraba encendido.")

    def acelerar(self, incremento: float) -> None:
        """Aumenta la velocidad del automóvil si el motor está encendido."""
        if not self.encendido:
            print(f"No se puede acelerar: el {self.marca} {self.modelo} está apagado.")
            return

        if incremento > 0:
            self.velocidad_actual += incremento
            print(f"El {self.marca} {self.modelo} aceleró a {self.velocidad_actual:.1f} km/h.")
        else:
            print("El incremento de velocidad debe ser mayor a 0.")

    def frenar(self, reduccion: float) -> None:
        """Reduce la velocidad del automóvil sin bajar de 0 km/h."""
        if reduccion > 0:
            self.velocidad_actual = max(0.0, self.velocidad_actual - reduccion)
            print(f"El {self.marca} {self.modelo} redujo su velocidad a {self.velocidad_actual:.1f} km/h.")
        else:
            print("La reducción de velocidad debe ser mayor a 0.")

    def mostrar_estado(self) -> None:
        """Muestra la ficha técnica y el estado actual del automóvil."""
        estado_motor = "Encendido" if self.encendido else "Apagado"
        print("-" * 45)
        print(f"Marca:     {self.marca}")
        print(f"Modelo:    {self.modelo}")
        print(f"Año:       {self.anio}")
        print(f"Motor:     {estado_motor}")
        print(f"Velocidad: {self.velocidad_actual:.1f} km/h")
        print("-" * 45)


def main() -> None:
    auto_1 = Automovil(marca="Toyota", modelo="Corolla", anio=2022)
    auto_2 = Automovil(marca="Chevrolet", modelo="Tracker", anio=2024)

    auto_1.mostrar_estado()
    auto_1.acelerar(40)
    auto_1.encender()
    auto_1.acelerar(60)
    auto_1.frenar(25)
    auto_1.mostrar_estado()

    auto_2.mostrar_estado()
    auto_2.encender()
    auto_2.acelerar(85)
    auto_2.mostrar_estado()


if __name__ == "__main__":
    main()