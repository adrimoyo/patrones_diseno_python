from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def ejecutar(self):
        pass


class Luz:
    def encender(self):
        print("La luz se ha encendido.")

    def apagar(self):
        print("La luz se ha apagado.")


class Persiana:
    def subir(self):
        print("La persiana se ha subido.")

    def bajar(self):
        print("La persiana se ha bajado.")


class Alarma:
    def activar(self):
        print("La alarma se ha activado.")

    def desactivar(self):
        print("La alarma se ha desactivado.")

class MandoControl:
    def __init__(self):
        self.comando = None

    def establecer_comando(self, comando):
        self.comando = comando

    def pulsar_boton(self):
        if self.comando is not None:
            self.comando.ejecutar()

class EncenderLuzCommand(Command):
    def __init__(self, luz):
        self.luz = luz

    def ejecutar(self):
        self.luz.encender()


class ApagarLuzCommand(Command):
    def __init__(self, luz):
        self.luz = luz

    def ejecutar(self):
        self.luz.apagar()


class SubirPersianaCommand(Command):
    def __init__(self, persiana):
        self.persiana = persiana

    def ejecutar(self):
        self.persiana.subir()


class BajarPersianaCommand(Command):
    def __init__(self, persiana):
        self.persiana = persiana

    def ejecutar(self):
        self.persiana.bajar()


class ActivarAlarmaCommand(Command):
    def __init__(self, alarma):
        self.alarma = alarma

    def ejecutar(self):
        self.alarma.activar()


class DesactivarAlarmaCommand(Command):
    def __init__(self, alarma):
        self.alarma = alarma

    def ejecutar(self):
        self.alarma

if __name__ == "__main__":
    luz = Luz()
    persiana = Persiana()
    alarma = Alarma()

    comando_encender_luz = EncenderLuzCommand(luz)
    comando_bajar_persiana = BajarPersianaCommand(persiana)
    comando_activar_alarma = ActivarAlarmaCommand(alarma)

    mando = MandoControl()

    print("CONTROL DOMOTICO")

    mando.establecer_comando(comando_encender_luz)
    mando.pulsar_boton()

    mando.establecer_comando(comando_bajar_persiana)
    mando.pulsar_boton()

    mando.establecer_comando(comando_activar_alarma)
    mando.pulsar_boton()