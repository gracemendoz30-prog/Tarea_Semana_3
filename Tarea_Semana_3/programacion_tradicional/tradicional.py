# Programación Tradicional: Gestion de Mascotas

# Función para registrar mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad

# Función para mostrar información
def mostrar_mascota(nombre, especie, edad):
    print("\n--- Información de la Mascota ---")
    print("Nombre :", nombre)
    print("Especie:", especie)
    print("Edad   :", edad)

# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)