'''
Una empresa de alquiler de coches necesita un modelo de datos básico para sus vehículos utilizando objetos.
Requerimientos de Ejecución:
1. Definir una clase Vehiculo con atributos: marca y modelo.
2. Incluir un método constructor __init__.
3. Incluir un método mostrar_info que imprima los datos del vehículo.
4. Crear una instancia de la clase e invocar el método.
'''

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_info(self):
        print(f'Vehículo marca {self.marca}, modelo {self.modelo}')

coche1 = Vehiculo('Audi', 'A4')
coche1.mostrar_info()