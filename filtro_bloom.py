from hashlib import sha256


class FiltroBloom:
    def __init__(self, tamano=64):
        self.tamano = tamano
        self.bits = 0

    def posiciones(self, url):
        for i in range(3):
            datos = f"{i}:{url}".encode()
            yield int(sha256(datos).hexdigest(), 16) % self.tamano

    def agregar(self, url):
        for pos in self.posiciones(url):
            self.bits |= 1 << pos

    def posiblemente_visitada(self, url):
        return all(self.bits & (1 << pos) for pos in self.posiciones(url))


if __name__ == "__main__":
    filtro = FiltroBloom()
    filtro.agregar("ejemplo.com/inicio")
    filtro.agregar("ejemplo.com/fotos")

    for url in ["ejemplo.com/fotos", "ejemplo.com/ayuda"]:
        if filtro.posiblemente_visitada(url):
            print(url, "ya podría haberse visitado")
        else:
            print(url, "no se ha visitado")
