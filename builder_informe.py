from abc import ABC, abstractmethod


class Informe:
    def __init__(self):
        self.portada = ""
        self.introduccion = ""
        self.desarrollo = ""
        self.conclusiones = ""
        self.bibliografia = ""

    def mostrar_informe(self):
        print("INFORME ACADEMICO")
        print(f"Portada: {self.portada}")
        print(f"Introduccion: {self.introduccion}")
        print(f"Desarrollo: {self.desarrollo}")
        print(f"Conclusiones: {self.conclusiones}")
        print(f"Bibliografia: {self.bibliografia}")


class BuilderInforme(ABC):
    def __init__(self):
        self.informe = Informe()

    @abstractmethod
    def construir_portada(self):
        pass

    @abstractmethod
    def construir_introduccion(self):
        pass

    @abstractmethod
    def construir_desarrollo(self):
        pass

    @abstractmethod
    def construir_conclusiones(self):
        pass

    @abstractmethod
    def construir_bibliografia(self):
        pass

    def obtener_informe(self):
        return self.informe

class DirectorInforme:
    def __init__(self, builder):
        self.builder = builder

    def construir_informe(self):
        self.builder.construir_portada()
        self.builder.construir_introduccion()
        self.builder.construir_desarrollo()
        self.builder.construir_conclusiones()
        self.builder.construir_bibliografia()

    def obtener_informe(self):
        return self.builder.obtener_informe()

class BuilderInformeBreve(BuilderInforme):
    def construir_portada(self):
        self.informe.portada = "Portada simple"

    def construir_introduccion(self):
        self.informe.introduccion = "Introduccion resumida del tema"

    def construir_desarrollo(self):
        self.informe.desarrollo = "Desarrollo breve con las ideas principales"

    def construir_conclusiones(self):
        self.informe.conclusiones = "Conclusiones breves"

    def construir_bibliografia(self):
        self.informe.bibliografia = "Bibliografia basica"


class BuilderInformeCompleto(BuilderInforme):
    def construir_portada(self):
        self.informe.portada = "Portada formal con titulo, autor y fecha"

    def construir_introduccion(self):
        self.informe.introduccion = "Introduccion detallada del tema"

    def construir_desarrollo(self):
        self.informe.desarrollo = "Desarrollo completo con explicaciones amplias"

    def construir_conclusiones(self):
        self.informe.conclusiones = "Conclusiones desarrolladas"

    def construir_bibliografia(self):
        self.informe.bibliografia = "Bibliografia completa con varias referencias"

if __name__ == "__main__":
    builder_breve = BuilderInformeBreve()
    director_breve = DirectorInforme(builder_breve)
    director_breve.construir_informe()
    informe_breve = director_breve.obtener_informe()

    print("INFORME BREVE")
    informe_breve.mostrar_informe()

    print()

    builder_completo = BuilderInformeCompleto()
    director_completo = DirectorInforme(builder_completo)
    director_completo.construir_informe()
    informe_completo = director_completo.obtener_informe()

    print("INFORME COMPLETO")
    informe_completo.mostrar_informe()