

class Mascota:

    # Atributo de clase para los sonidos conocidos por especie
    SONIDOS = {
        "perro": "Guau guau",
        "gato": "Miauuu",
        "vaca": "Muuu",
        "pato": "Cuac cuac",
    }

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"{self.nombre} es un(a) {self.especie} de {self.edad} año(s).")

    def hacer_sonido(self):
        # Busco la especie en el diccionario; si no está, usa "..."
        sonido = self.SONIDOS.get(self.especie.lower(), "...")
        print(f"{self.nombre}: {sonido}")
