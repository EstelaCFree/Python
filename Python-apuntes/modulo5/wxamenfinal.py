'''
Un centro educativo requiere un sistema que permita registrar alumnos, sus notas y calcular si están aprobados, manejando posibles errores de datos.
Requerimientos de Ejecución:
1. Crear una clase Alumno con nombre y una lista de notas.
2. Crear un método para calcular el promedio de notas.
3. Manejar mediante excepciones (try-except) si se intenta promediar una lista vacía (ZeroDivisionError).
4. El programa debe permitir añadir un alumno y mostrar su estado final (Aprobado ). ≥5.0
'''

class Alumno:
    def __init__(self, nombre, notas: list[float]):
        self.nombre = nombre
        self.notas = notas

    def notapromedio(self):
        try:
            return sum(self.notas) / len(self.notas)
        except ZeroDivisionError:
            print('No se puede calcular el promedio porque no tiene notas')
            return None
        except TypeError:
            print('Hay notas que no son números')
            return None
        except Exception as error:
            print('Ha ocurrido un error', error)
            return None

    def estado_notas(self):
        nota_media = self.notapromedio()
        if nota_media is None:
            print(f'{self.nombre}: alumno/a sin calificar')
        elif nota_media >= 5.0:
            print(f'{self.nombre}: Aprobado, con nota media {nota_media:.2f}')
        else:
            print(f'{self.nombre}: Suspenso, con nota media {nota_media:.2f}')

def nuevo_alumno():
    nombre = input('Nombre del alumno: ')
    texto = input('Notas separadas por espacios (vacío si no tiene): ')
    notas = []
    for nota in texto.split():
        try:
            notas.append(float(nota))
        except ValueError:
            print(f'"{nota}" no es una nota válida, se ignora')
    return Alumno(nombre, notas)

alumnos = []
alumnos.append(nuevo_alumno())

alumnos.append(Alumno('Ana', [7, 5.5, 8]))     # aprobado
alumnos.append(Alumno('Luis', [3, 4.5, 2]))    # suspenso
alumnos.append(Alumno('Marta', []))            # lista vacía -> ZeroDivisionError

for alumno in alumnos:
    alumno.estado_notas()

        
 
