class Motocicleta:
    """Representa una motocicleta del mundo real con sus atributos y acciones básicas."""

    def __init__(
        self,
        marca: str,
        modelo: str,
        cilindraje_cc: int,
        encendida: bool = False,
        kilometraje: float = 0.0,
    ):
        self.marca = marca
        self.modelo = modelo
        self.cilindraje_cc = cilindraje_cc
        self.encendida = encendida
        self.kilometraje = kilometraje

    def encender(self) -> str:
        """Enciende el motor si estaba apagado."""
        if not self.encendida:
            self.encendida = True
            return f"{self.marca} {self.modelo}: Motor encendido."
        return f"{self.marca} {self.modelo}: El motor ya está encendido."

    def apagar(self) -> str:
        """Apaga el motor si estaba encendido."""
        if self.encendida:
            self.encendida = False
            return f"{self.marca} {self.modelo}: Motor apagado."
        return f"{self.marca} {self.modelo}: El motor ya está apagado."

    def recorrer_distancia(self, km: float) -> str:
        """Suma kilómetros recorridos si la motocicleta está encendida."""
        if km <= 0:
            return "La distancia debe ser mayor que 0 km."
        if not self.encendida:
            return f"{self.marca} {self.modelo}: Enciende la motocicleta antes de avanzar."
        self.kilometraje += km
        return (
            f"{self.marca} {self.modelo} recorrió {km} km. "
            f"Kilometraje total: {self.kilometraje:.1f} km."
        )

    def mostrar_estado(self) -> str:
        """Devolver un resumen del estado actual de la motocicleta."""
        estado_motor = "Encendida" if self.encendida else "Apagada"
        return (
            f"[{self.marca} {self.modelo} | {self.cilindraje_cc} cc | "
            f"Motor: {estado_motor} | Km: {self.kilometraje:.1f}]"
        )


def main() -> None:
    
    moto_1 = Motocicleta(
        marca="Yamaha",
        modelo="MT-03",
        cilindraje_cc=321,
        kilometraje=1450.0,
    )
    moto_2 = Motocicleta(
        marca="Yamaha",
        modelo="FZ250",
        cilindraje_cc=249,
        kilometraje=70450.5,
    )

    print("--- Estado inicial ---")
    print(moto_1.mostrar_estado())
    print(moto_2.mostrar_estado())

    print("\n--- Pruebas con Objeto 1 ---")
    print(moto_1.recorrer_distancia(18.5))  # Intento con motor apagado
    print(moto_1.encender())
    print(moto_1.recorrer_distancia(18.5))
    print(moto_1.apagar())

    print("\n--- Pruebas con Objeto 2 ---")
    print(moto_2.encender())
    print(moto_2.recorrer_distancia(42.0))
    print(moto_2.mostrar_estado())


if __name__ == "__main__":
    main()