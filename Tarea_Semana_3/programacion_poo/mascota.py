# Clase Mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n--- Información de la Mascota ---")
        print("Nombre :", self.nombre)
        print("Especie:", self.especie)
        print("Edad   :", self.edad)

    def hacer_sonido(self):
        print(self.nombre + " está haciendo un sonido: ¡Guau/Miau!")