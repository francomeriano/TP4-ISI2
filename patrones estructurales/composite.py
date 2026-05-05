class Componente:
    def mostrar(self, nivel=0):
        pass


class Pieza(Componente):
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self, nivel=0):
        print("  " * nivel + f"Pieza: {self.nombre}")


class Conjunto(Componente):
    def __init__(self, nombre):
        self.nombre = nombre
        self.componentes = []

    def agregar(self, componente):
        self.componentes.append(componente)

    def mostrar(self, nivel=0):
        print("  " * nivel + f"Conjunto: {self.nombre}")
        for c in self.componentes:
            c.mostrar(nivel + 1)


# TEST
print("\n=== COMPOSITE ===")

producto = Conjunto("Producto Principal")

for i in range(3):
    subconjunto = Conjunto(f"Subconjunto {i+1}")
    for j in range(4):
        subconjunto.agregar(Pieza(f"Pieza {i+1}.{j+1}"))
    producto.agregar(subconjunto)

opcional = Conjunto("Subconjunto Opcional")
for j in range(4):
    opcional.agregar(Pieza(f"Pieza Opcional {j+1}"))

producto.agregar(opcional)

producto.mostrar()