import math

class FiguraGeometrica:

    def __init__(self):
        self.__volumen = 0.0
        self.__superficie = 0.0

    def set_volumen(self, volumen):
        self.__volumen = volumen

    def set_superficie(self, superficie):
        self.__superficie = superficie

    def get_volumen(self):
        return self.__volumen

    def get_superficie(self):
        return self.__superficie

class Cilindro(FiguraGeometrica):
    def __init__(self, radio, altura):
        super().__init__()
        self.radio = radio
        self.altura = altura
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return math.pi * self.altura * math.pow(self.radio, 2)

    def calcular_superficie(self):
        area_lado = 2 * math.pi * self.radio * self.altura
        area_bases = 2 * math.pi * math.pow(self.radio, 2)
        return area_lado + area_bases

class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__()
        self.radio = radio
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return (4 / 3) * math.pi * math.pow(self.radio, 3)

    def calcular_superficie(self):
        return 4 * math.pi * math.pow(self.radio, 2)


class Piramide(FiguraGeometrica):

    def __init__(self, base, altura, apotema):
        super().__init__()
        self.base = base
        self.altura = altura
        self.apotema = apotema
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return (math.pow(self.base, 2) * self.altura) / 3

    def calcular_superficie(self):
        area_base = math.pow(self.base, 2)
        area_lados = 2 * self.base * self.apotema
        return area_base + area_lados

class Cubo(FiguraGeometrica):
    def __init__(self, lado):
        super().__init__()
        self.lado = lado
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return math.pow(self.lado, 3)

    def calcular_superficie(self):
        return 6 * math.pow(self.lado, 2)


class Prisma(FiguraGeometrica):

    def __init__(self, largo, ancho, altura):
        super().__init__()
        self.largo = largo
        self.ancho = ancho
        self.altura = altura
        self.set_volumen(self.calcular_volumen())
        self.set_superficie(self.calcular_superficie())

    def calcular_volumen(self):
        return self.largo * self.ancho * self.altura

    def calcular_superficie(self):
        return 2 * (self.largo * self.ancho
                    + self.largo * self.altura
                    + self.ancho * self.altura)
