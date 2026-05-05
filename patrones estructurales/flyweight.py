class Flyweight:
    def __init__(self, tipo):
        self.tipo = tipo

    def mostrar(self, posicion):
        print(f"Tipo: {self.tipo}, Posición: {posicion}")


class FlyweightFactory:
    def __init__(self):
        self.objetos = {}

    def obtener(self, tipo):
        if tipo not in self.objetos:
            self.objetos[tipo] = Flyweight(tipo)
        return self.objetos[tipo]


# TEST
print("\n=== FLYWEIGHT ===")

factory = FlyweightFactory()

obj1 = factory.obtener("piezaA")
obj2 = factory.obtener("piezaA")

obj1.mostrar((10, 20))
obj2.mostrar((30, 40))