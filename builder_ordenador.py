from abc import ABC, abstractmethod


class Ordenador:
    def __init__(self):
        self.procesador = ""
        self.ram = ""
        self.almacenamiento = ""
        self.tarjeta_grafica = ""
        self.sistema_operativo = ""

    def mostrar_configuracion(self):
        print("Configuracion del ordenador:")
        print(f"Procesador: {self.procesador}")
        print(f"RAM: {self.ram}")
        print(f"Almacenamiento: {self.almacenamiento}")
        print(f"Tarjeta grafica: {self.tarjeta_grafica}")
        print(f"Sistema operativo: {self.sistema_operativo}")


class BuilderOrdenador(ABC):
    def __init__(self):
        self.ordenador = Ordenador()

    @abstractmethod
    def construir_procesador(self):
        pass

    @abstractmethod
    def construir_ram(self):
        pass

    @abstractmethod
    def construir_almacenamiento(self):
        pass

    @abstractmethod
    def construir_tarjeta_grafica(self):
        pass

    @abstractmethod
    def construir_sistema_operativo(self):
        pass

    def obtener_ordenador(self):
        return self.ordenador
    
class Director:
    def __init__(self, builder):
        self.builder = builder

    def construir_ordenador(self):
        self.builder.construir_procesador()
        self.builder.construir_ram()
        self.builder.construir_almacenamiento()
        self.builder.construir_tarjeta_grafica()
        self.builder.construir_sistema_operativo()

    def obtener_ordenador(self):
        return self.builder.obtener_ordenador()

class BuilderOrdenadorOficina(BuilderOrdenador):
    def construir_procesador(self):
        self.ordenador.procesador = "Intel i5"

    def construir_ram(self):
        self.ordenador.ram = "8 GB"

    def construir_almacenamiento(self):
        self.ordenador.almacenamiento = "256 GB SSD"

    def construir_tarjeta_grafica(self):
        self.ordenador.tarjeta_grafica = "Integrada"

    def construir_sistema_operativo(self):
        self.ordenador.sistema_operativo = "Windows 11"


class BuilderOrdenadorGaming(BuilderOrdenador):
    def construir_procesador(self):
        self.ordenador.procesador = "Intel i7"

    def construir_ram(self):
        self.ordenador.ram = "32 GB"

    def construir_almacenamiento(self):
        self.ordenador.almacenamiento = "1 TB SSD"

    def construir_tarjeta_grafica(self):
        self.ordenador.tarjeta_grafica = "NVIDIA RTX 4070"

    def construir_sistema_operativo(self):
        self.ordenador.sistema_operativo = "Windows 11"

if __name__ == "__main__":
    builder_oficina = BuilderOrdenadorOficina()
    director_oficina = Director(builder_oficina)
    director_oficina.construir_ordenador()
    ordenador_oficina = director_oficina.obtener_ordenador()

    print("ORDENADOR DE OFICINA")
    ordenador_oficina.mostrar_configuracion()

    print()

    builder_gaming = BuilderOrdenadorGaming()
    director_gaming = Director(builder_gaming)
    director_gaming.construir_ordenador()
    ordenador_gaming = director_gaming.obtener_ordenador()

    print("ORDENADOR GAMING")
    ordenador_gaming.mostrar_configuracion()