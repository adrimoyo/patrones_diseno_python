from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def ejecutar(self):
        pass


class EditorTexto:
    def __init__(self):
        self.contenido = ""

    def escribir(self, texto):
        self.contenido += texto
        print(f"Texto actual: {self.contenido}")

    def borrar(self):
        self.contenido = ""
        print("El contenido se ha borrado.")

    def guardar(self):
        print(f"Documento guardado con este contenido: {self.contenido}")

class BotonEditor:
    def __init__(self):
        self.comando = None

    def establecer_comando(self, comando):
        self.comando = comando

    def pulsar_boton(self):
        if self.comando is not None:
            self.comando.ejecutar()

class EscribirCommand(Command):
    def __init__(self, editor, texto):
        self.editor = editor
        self.texto = texto

    def ejecutar(self):
        self.editor.escribir(self.texto)


class BorrarCommand(Command):
    def __init__(self, editor):
        self.editor = editor

    def ejecutar(self):
        self.editor.borrar()


class GuardarCommand(Command):
    def __init__(self, editor):
        self.editor = editor

    def ejecutar(self):
        self.editor.guardar()

if __name__ == "__main__":
    editor = EditorTexto()

    comando_escribir = EscribirCommand(editor, "Hola, este es un ejemplo. ")
    comando_guardar = GuardarCommand(editor)
    comando_borrar = BorrarCommand(editor)

    boton = BotonEditor()

    print("EDITOR DE TEXTO")

    boton.establecer_comando(comando_escribir)
    boton.pulsar_boton()

    boton.establecer_comando(comando_guardar)
    boton.pulsar_boton()

    boton.establecer_comando(comando_borrar)
    boton.pulsar_boton()