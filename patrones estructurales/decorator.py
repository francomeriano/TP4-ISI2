class Numero:
    def __init__(self, valor):
        self.valor = valor

    def resultado(self):
        return self.valor


class Decorador:
    def __init__(self, numero):
        self.numero = numero

    def resultado(self):
        return self.numero.resultado()


class Sumar2(Decorador):
    def resultado(self):
        return self.numero.resultado() + 2


class Multiplicar2(Decorador):
    def resultado(self):
        return self.numero.resultado() * 2


class Dividir3(Decorador):
    def resultado(self):
        return self.numero.resultado() / 3


# TEST
print("\n=== DECORATOR ===")

num = Numero(9)
print("Base:", num.resultado())

num = Sumar2(num)
num = Multiplicar2(num)
num = Dividir3(num)

print("Decorado:", num.resultado())