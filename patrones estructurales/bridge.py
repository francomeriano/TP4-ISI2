class Tren5m:
    def producir(self):
        return "Lámina de 5 metros"


class Tren10m:
    def producir(self):
        return "Lámina de 10 metros"


class Lamina:
    def __init__(self, tren):
        self.tren = tren

    def producir(self):
        print(f"Produciendo: {self.tren.producir()}")


# TEST
print("\n=== BRIDGE ===")
lamina1 = Lamina(Tren5m())
lamina1.producir()

lamina2 = Lamina(Tren10m())
lamina2.producir()