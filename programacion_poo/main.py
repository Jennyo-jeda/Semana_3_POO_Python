
from mascota import Mascota


def crear_mascota(numero):
    # Pedimos los datos y devolvemos un objeto Mascota
    print(f"\n> Datos de la mascota #{numero}")
    nombre = input("Nombre: ")
    especie = input("Especie (perro, gato, vaca, pato): ")
    edad = input("Edad: ")
    return Mascota(nombre, especie, edad)


def main():
    # llamamos para crear primera mascota
    primera = crear_mascota(1)
    # llamamos para crear segunda mascota
    segunda = crear_mascota(2)

    print("\n===== RESULTADOS =====")
    primera.mostrar_informacion()
    primera.hacer_sonido()
    segunda.mostrar_informacion()
    segunda.hacer_sonido()


if __name__ == "__main__":
    main()
