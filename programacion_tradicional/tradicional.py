"""Registro de una mascota usando funciones y un diccionario."""


def pedir_texto(mensaje):
    # Le repetimos la pregunta mientras la respuesta esté vacía
    texto = input(mensaje).strip()
    while texto == "":
        print("Este dato es obligatorio.")
        texto = input(mensaje).strip()
    return texto


def pedir_edad():
    # Solo acepta números enteros positivos o cero
    edad = input("¿Cuántos años tiene? ")
    while not edad.isdecimal():
        print("Escriba la edad con números.")
        edad = input("¿Cuántos años tiene? ")
    return int(edad)


def registrar():
    # guardamos la data agrupada en un diccionario
    datos = {
        "nombre": pedir_texto("¿Cómo se llama su mascota? "),
        "especie": pedir_texto("¿Qué animal es? "),
        "edad": pedir_edad(),
    }
    return datos


def mostrar(datos):
    # Recorremos el diccionario e imprime cada dato
    print("\n********** FICHA **********")
    for clave, valor in datos.items():
        print(f"* {clave.capitalize()}: {valor}")
    print("***************************")


def main():
    ficha = registrar()
    mostrar(ficha)


if __name__ == "__main__":
    main()
