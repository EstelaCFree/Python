# Módulo 6 · Ficheros, formatos de datos y bases de datos

Apuntes de cierre del curso, elaborados a partir del PDF general de Ana Isabel Vegas, los ejemplos 15–20, los archivos de datos que has añadido y tus ejercicios personales. Actualización: 30 de noviembre de 2026.

**Organización:** este módulo 6 es una división de tus apuntes para estudiar con comodidad. En el PDF oficial, los ficheros siguen dentro del módulo 5, pp. 80–83. El PDF disponible tiene 84 páginas y no desarrolla CSV, XML, JSON, SQLite ni MySQL; esas ampliaciones proceden de los ZIP nuevos. Los apuntes de [POO del módulo 5](../modulo5/modulo5_apuntes_ampliados.md) se mantienen aparte.

**Material integrado:** los 14 archivos Python de `Ejemplo15_Ficheros_Texto`, `Ejemplo16_CSV`, `Ejemplo17_XML`, `Ejemplo18_JSON`, `Ejemplo19_sqlite3` y `Ejemplo20_mysql`. Se han revisado también los TXT, CSV, XML y la base `tienda.db` de la carpeta. El ejemplo 14 de POO no ha cambiado desde la revisión anterior.

**Cómo leerlo:** **Clase** identifica el contenido de los ejemplos; **Aclaración** precisa una idea; **Corrección** señala un problema comprobado o una afirmación que necesita matiz; **Ampliación práctica** añade herramientas útiles para tus aplicaciones, análisis de datos y automatización. Las ampliaciones no se atribuyen a lo explicado oralmente por la profesora.

**Conservación de originales:** no se han modificado los ZIP, los datos de clase, la base de datos ni tus ejercicios. Los ejemplos adaptados escriben en una carpeta llamada `practica_modulo6` o utilizan una base de datos en memoria. MySQL se explica con configuración propia, sin reproducir las credenciales de los archivos originales.

**Para ejecutar los ejemplos:** los bloques Python incluyen sus importaciones y no requieren ejecutar bloques anteriores. Cuando leen `fichero.txt`, `empleados.csv` o `empleados.xml`, necesitan esos archivos de clase y se ejecutan desde la carpeta `Python-clase`. Las rutas de salida se crean bajo el directorio desde el que ejecutes el programa. Los ejemplos de MySQL requieren además un servidor y un conector; no funcionan solo por tener Python instalado. Los bloques `text`, `json`, `xml`, `sql` y `bash` son fragmentos del formato indicado, resultados o comandos, no programas Python completos.

## Índice

1. [Qué significa guardar datos](#1-qué-significa-guardar-datos)
2. [Rutas, carpeta de trabajo y codificación](#2-rutas-carpeta-de-trabajo-y-codificación)
3. [Abrir y cerrar archivos](#3-abrir-y-cerrar-archivos)
4. [Leer texto y entender el cursor](#4-leer-texto-y-entender-el-cursor)
5. [Escribir, añadir y borrar](#5-escribir-añadir-y-borrar)
6. [Ejercicio de copia en mayúsculas](#6-ejercicio-de-copia-en-mayúsculas)
7. [Gestionar errores de archivos](#7-gestionar-errores-de-archivos)
8. [CSV: filas, columnas y cabeceras](#8-csv-filas-columnas-y-cabeceras)
9. [Leer CSV con reader y DictReader](#9-leer-csv-con-reader-y-dictreader)
10. [Escribir CSV con writer y DictWriter](#10-escribir-csv-con-writer-y-dictwriter)
11. [XML: árboles, elementos y atributos](#11-xml-árboles-elementos-y-atributos)
12. [Crear y guardar un empleado en XML](#12-crear-y-guardar-un-empleado-en-xml)
13. [JSON: sintaxis y correspondencia con Python](#13-json-sintaxis-y-correspondencia-con-python)
14. [Dumps, loads, dump y load](#14-dumps-loads-dump-y-load)
15. [Convertir objetos propios a JSON y recuperarlos](#15-convertir-objetos-propios-a-json-y-recuperarlos)
16. [SQLite: conexión, tabla y cursor](#16-sqlite-conexión-tabla-y-cursor)
17. [CRUD y consultas del ejemplo 19](#17-crud-y-consultas-del-ejemplo-19)
18. [Transacciones, repeticiones y control de errores](#18-transacciones-repeticiones-y-control-de-errores)
19. [MySQL y sus dos conectores](#19-mysql-y-sus-dos-conectores)
20. [Caso completo: CSV a SQLite y JSON](#20-caso-completo-csv-a-sqlite-y-json)
21. [Aplicaciones a tus proyectos y al examen final](#21-aplicaciones-a-tus-proyectos-y-al-examen-final)
22. [Elegir formato y mejorar una importación](#22-elegir-formato-y-mejorar-una-importación)
23. [Repaso, prácticas y correcciones](#23-repaso-prácticas-y-correcciones)
24. [Fuentes y mapa del material revisado](#24-fuentes-y-mapa-del-material-revisado)

## 1. Qué significa guardar datos

Hasta ahora tus programas creaban variables, listas, diccionarios y objetos. Mientras el proceso está funcionando, puede trabajar con ellos en memoria. Para recuperar información en otra ejecución necesitas conservarla en algún medio: por ejemplo, un archivo o una base de datos.

Esa capacidad se llama **persistencia**. Guardar un objeto en una variable no lo escribe automáticamente en disco. Del mismo modo, abrir un archivo no convierte automáticamente su contenido en objetos de tus clases.

El recorrido habitual es:

1. Leer datos de un archivo o servicio.
2. Interpretar su estructura.
3. Convertir y comprobar los valores.
4. Trabajar con ellos en Python.
5. Guardar los resultados en el formato que necesites.

| Recurso | Cómo organiza la información | Ejemplo de clase |
|---|---|---|
| Texto plano | Una secuencia de caracteres y líneas. | `fichero.txt`. |
| CSV | Registros tabulares: filas y columnas. | `empleados.csv`. |
| XML | Un árbol de elementos con etiquetas y atributos. | `empleados.xml`. |
| JSON | Valores, objetos y arrays que pueden anidarse. | Textos de `Ejemplo18_JSON`. |
| SQLite | Tablas consultables con SQL en una base local. | `tienda.db`. |
| MySQL | Tablas gestionadas por un servidor. | Conexiones del ejemplo 20. |

CSV, XML y JSON también se pueden guardar en archivos de texto. La diferencia es que su contenido sigue una estructura que un programa puede interpretar. Una base SQLite, en cambio, no se trata como un texto que deba abrirse con `read()`.

## 2. Rutas, carpeta de trabajo y codificación

### 2.1. Ruta absoluta y ruta relativa

Una ruta absoluta indica la ubicación completa. Una relativa parte del **directorio de trabajo actual**. No tiene por qué partir de la carpeta en la que está el archivo `.py`.

```python
from pathlib import Path

print("Carpeta de trabajo:", Path.cwd())
print("Ruta que se utilizaría:", Path("fichero.txt").resolve())
print("¿Existe el archivo?:", Path("fichero.txt").is_file())
```

Si `open("fichero.txt")` no encuentra un archivo que tú ves en otra carpeta, comprueba primero desde dónde se está ejecutando el programa.

**Ampliación práctica:** `Path` permite construir rutas con `/`, por ejemplo `Path("practica_modulo6") / "salida.txt"`. Ese operador compone una ruta; no está dividiendo números. Para construir una ruta junto al script, en un archivo `.py` puedes usar `Path(__file__).resolve().parent`; `__file__` no está disponible en todos los entornos interactivos.

### 2.2. Qué hace el prefijo r

En `escritura.py` aparece la explicación de una «función raw». **Corrección:** `r"..."` es una forma de escribir un literal de cadena, no una función. Evita interpretar muchas secuencias con barra invertida como escapes.

Por ejemplo, `r"C:\datos\notas.txt"` conserva esas barras. En una ruta con barras normales, como `/carpeta/notas.txt`, no suele hacer falta ese prefijo. `r` no comprueba que exista la ruta ni abre el archivo.

### 2.3. Codificación y saltos de línea

`encoding="utf-8"` indica cómo convertir entre caracteres y bytes al leer o escribir texto. Permite indicar explícitamente el acuerdo utilizado para tildes y otros caracteres. Si un archivo se guardó con otra codificación, debes leerlo con la que corresponda; escribir `utf-8` no arregla por sí solo un archivo de origen distinto.

`\n` representa un salto de línea dentro de una cadena. No es lo mismo conservar un salto que quitar espacios de la línea: en el archivo de clase hay espacios finales que `splitlines()` no elimina.

En modo binario se trabaja con `bytes` y no se pasa una codificación de texto. En esta unidad nos centramos en archivos de texto y en la biblioteca de cada formato.

## 3. Abrir y cerrar archivos

**Fuentes:** PDF, pp. 80–83; `Ejemplo15_Ficheros_Texto/escritura.py` y `lectura.py`.

`open` devuelve un objeto archivo. Sobre ese objeto puedes llamar a métodos como `read`, `write`, `seek` y `close`.

| Modo | Uso | Si existe | Si no existe |
|---|---|---|---|
| `r` o `rt` | Leer texto. | Lo abre sin vaciar. | Lanza `FileNotFoundError`. |
| `w` o `wt` | Escribir texto. | Lo vacía al abrir. | Lo crea si la ubicación lo permite. |
| `a` o `at` | Añadir al final. | Conserva lo anterior. | Lo crea si la ubicación lo permite. |
| `x` o `xt` | Crear para escribir. | Lanza `FileExistsError`. | Lo crea si la ubicación lo permite. |
| `r+` | Leer y escribir. | Conserva el contenido inicial. | No lo crea. |
| `w+` o `w+t` | Leer y escribir. | Lo vacía. | Lo crea. |
| `a+` | Leer y añadir. | Las escrituras se añaden al final. | Lo crea. |

`t` significa texto y es el comportamiento habitual por defecto. `b` indica modo binario. `+` añade capacidad de lectura y escritura; no significa «añadir al final». El modo de lectura predeterminado es `r`.

### 3.1. Cierre explícito y with

Los originales utilizan apertura y cierre explícitos. Esta es una forma válida de lectura cuando todo va bien:

```python
fichero = open("fichero.txt", "rt", encoding="utf-8")
try:
    texto = fichero.read()
    print(texto)
finally:
    fichero.close()
```

La apertura se hace antes de entrar al `try`; si falla, no se intenta cerrar una variable que no llegó a asignarse. Si la lectura falla después de abrir, el `finally` permite cerrar.

La forma que utilizaremos con más frecuencia es:

```python
with open("fichero.txt", "rt", encoding="utf-8") as fichero:
    texto = fichero.read()

print(texto)
```

`with` gestiona el cierre al salir del bloque, también cuando se produce una excepción durante su uso. El texto leído sigue disponible después de cerrar el archivo; lo que ya no debes intentar es seguir leyendo de ese objeto archivo cerrado.

## 4. Leer texto y entender el cursor

**Fuente:** `Ejemplo15_Ficheros_Texto/lectura.py`.

El archivo de clase contiene cuatro líneas. La última no termina con un salto de línea. La lectura avanza una posición interna del archivo, a la que en clase se llama **cursor**.

```python
with open("fichero.txt", "rt", encoding="utf-8") as fichero:
    texto = fichero.read()
    print("Tipo de read:", type(texto).__name__)
    print("Separado con splitlines:", texto.splitlines())

    print("Otra lectura al llegar al final:", repr(fichero.read()))

    fichero.seek(0)
    print("Con readlines:", fichero.readlines())

    fichero.seek(0)
    print("Con list:", list(fichero))
```

Resultados relevantes con el archivo actual:

```text
Tipo de read: str
Separado con splitlines: ['Esto es una prueba', 'para ver como ', 'manejamos los ', 'ficheros de texto']
Otra lectura al llegar al final: ''
Con readlines: ['Esto es una prueba\n', 'para ver como \n', 'manejamos los \n', 'ficheros de texto']
Con list: ['Esto es una prueba\n', 'para ver como \n', 'manejamos los \n', 'ficheros de texto']
```

| Operación | Resultado | ¿Qué ocurre con la posición? |
|---|---|---|
| `read()` | Un `str` con el contenido restante. | Avanza hasta el final de lo leído. |
| `readline()` | Un `str` con una línea. | Avanza esa línea. |
| `readlines()` | Una lista de líneas. | Consume las líneas restantes. |
| `list(fichero)` | Una lista al recorrer las líneas restantes. | También avanza. |
| `texto.splitlines()` | Una lista obtenida de una cadena ya leída. | No mueve el archivo; trabaja con `texto`. |
| `seek(0)` | Vuelve al principio del archivo. | Cambia la posición. |

**Diferencia importante:** `readlines()` suele conservar los saltos de línea que existan; `splitlines()` los elimina por defecto. Ninguno elimina automáticamente todos los espacios de cada línea.

`read()` al final devuelve `""`, una cadena vacía; no vuelve a empezar por sí mismo. En un flujo de texto utiliza `seek(0)` para este caso de volver al inicio; no supongas que cualquier desplazamiento arbitrario representa un número de caracteres.

### 4.1. Leer sin cargar todas las líneas

Para procesar un archivo grande suele bastar recorrerlo:

```python
with open("fichero.txt", "rt", encoding="utf-8") as fichero:
    for numero, linea in enumerate(fichero, start=1):
        texto_linea = linea.rstrip("\n")
        print(f"{numero}: {texto_linea}")
```

El recorrido va obteniendo líneas y no crea primero una lista con todo el contenido. Se retira aquí el salto final de línea para evitar que `print` añada otra línea vacía; no se eliminan por ello los espacios finales del texto.

## 5. Escribir, añadir y borrar

**Fuente:** `escritura.py` y ejemplos de las pp. 82–83.

Los siguientes archivos son de práctica y se crean en una carpeta propia:

```python
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
ruta = carpeta / "notas_texto.txt"

with ruta.open("w", encoding="utf-8") as fichero:
    fichero.write("Primera línea\n")

with ruta.open("a", encoding="utf-8") as fichero:
    fichero.write("Segunda línea\n")

with ruta.open("r", encoding="utf-8") as fichero:
    print(fichero.read(), end="")
```

Salida:

```text
Primera línea
Segunda línea
```

`write()` no añade un salto de línea automáticamente. En texto espera una cadena; para escribir un número debes convertirlo con `str` o incluirlo en una f-string. Su retorno es la cantidad de caracteres escritos, no el texto guardado.

Al ejecutar otra vez este bloque, el primer `w` vuelve a empezar el archivo de práctica. Si solo ejecutaras la parte de `a`, se añadiría otra línea cada vez.

### 5.1. Borrar el archivo y vaciarlo son operaciones distintas

El PDF utiliza `os.remove` tras comprobar la existencia de una ruta. Como ampliación, `Path.unlink` permite eliminar un archivo. En ambos casos se elimina la entrada del archivo; abrir con `w` solo vacía su contenido.

```python
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
ruta = carpeta / "solo_para_borrar.txt"
ruta.write_text("Archivo temporal del ejemplo", encoding="utf-8")

try:
    ruta.unlink()
except FileNotFoundError:
    print("Ya no existía")
else:
    print("Archivo de práctica eliminado")
```

La captura de `FileNotFoundError` permite atender el caso de que ya no exista al intentar borrarlo. No es necesario borrar los datos originales para practicar.

## 6. Ejercicio de copia en mayúsculas

**Fuente:** `Ejemplo15_Ficheros_Texto/ejercicio_lectura_escritura.py`.

El enunciado pide leer `fichero.txt`, convertir el contenido a mayúsculas, copiarlo a `fichero2.txt` usando lectura y escritura y, al terminar, leer el resultado.

En la carpeta ya están ambos archivos; se ha comprobado que `fichero2.txt` contiene la versión en mayúsculas del original actual. Para conservarlos, la adaptación guarda otra copia en la carpeta de práctica.

```python
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
destino = carpeta / "fichero_mayusculas.txt"

with open("fichero.txt", "rt", encoding="utf-8") as lectura:
    with destino.open("w+t", encoding="utf-8") as escritura:
        for linea in lectura:
            escritura.write(linea.upper())

        escritura.seek(0)
        texto = escritura.read()

print(texto)
```

Recorrido:

1. `rt` abre el origen sin modificarlo.
2. `w+t` crea o vacía la copia y permite escribir y leer.
3. Cada línea se transforma con `upper()` y se escribe.
4. La posición de la copia queda al final de las escrituras.
5. `seek(0)` vuelve al inicio para que `read()` recupere el texto.
6. Al salir de los bloques se cierran los dos archivos.

Sin el paso 5, la lectura desde el final devolvería una cadena vacía. Otra solución válida sería cerrar la escritura y volver a abrir la copia en modo `r`.

La solución original usa `readlines()` para crear una lista; esta versión recorre directamente el archivo. Ambas realizan la misma transformación para estos datos.

## 7. Gestionar errores de archivos

En los originales hay dos situaciones que conviene corregir al reutilizarlos:

| Archivo | Qué ocurre si falla open | Adaptación |
|---|---|---|
| `lectura.py` | Captura el fallo, pero después intenta usar `fichero` fuera del `try`; puede no estar definido. | Leer solo si la apertura ha terminado bien, o incluirla en un `with` dentro del `try`. |
| `escritura.py` | El `finally` intenta `fichero.close()` aunque no se haya asignado el archivo. | Usar `with` o cerrar únicamente un recurso que sí se haya abierto. |

Capturar una excepción no crea el archivo ni permite continuar cualquier operación como si hubiera salido bien.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "no_creado.txt"
    try:
        with ruta.open("r", encoding="utf-8") as fichero:
            print(fichero.read())
    except FileNotFoundError:
        print("No existe el archivo solicitado.")
    except UnicodeDecodeError:
        print("El contenido no coincide con la codificación esperada.")
    except OSError as error:
        print("No se ha podido leer el archivo:", error)
```

El ejemplo crea una carpeta temporal vacía, no el archivo: por eso muestra de forma reproducible el primer mensaje. `TemporaryDirectory` elimina esa carpeta temporal al salir del bloque.

Los errores concretos se atienden antes que la familia amplia `OSError`. Un `except:` sin tipo es más amplio de lo necesario para estas operaciones. No debes convertir un fallo de lectura en un mensaje de «copia completada».

## 8. CSV: filas, columnas y cabeceras

**Fuentes:** `Ejemplo16_CSV/lectura.py`, `escritura.py` y los tres CSV de clase.

CSV es un formato de texto para datos tabulares. Una fila representa un registro y un separador divide sus campos. El nombre viene de valores separados por comas, pero puedes configurar otro delimitador, como `;`.

El archivo `empleados.csv` tiene esta estructura:

```text
Id,Nombre,Apellido,Email,Sueldo
1,Juan,Lopez,juan@gmail.com,47000
2,Maria,Rodriguez,maria@hotmail.com,62000
3,Pedro,Sanz,pedro@gmail.com,52000
4,Laura,Arias,laura@gmail.com,69000
```

| Concepto | En este archivo |
|---|---|
| Cabecera | Primera fila, con los nombres de las columnas. |
| Delimitador | Coma. |
| Registro | Una fila de empleado. |
| Campo | Por ejemplo, `Nombre` o `Sueldo`. |

No conviene separar cada fila con `split(",")`: un campo puede contener una coma protegida por comillas, como `"Madrid, centro"`. El módulo `csv` interpreta esos casos.

**Aclaración:** que un CSV se abra en Excel no significa que contenga tipos de celda de Excel, hojas, fórmulas o formatos de color. Al leerlo con los lectores de los ejemplos obtendrás cadenas de texto, aunque parezcan números.

## 9. Leer CSV con reader y DictReader

### 9.1. reader entrega listas

```python
import csv

with open("empleados.csv", "r", encoding="utf-8", newline="") as fichero:
    lector = csv.reader(fichero, delimiter=",")
    for fila in lector:
        print(fila)
```

La primera fila también se entrega como lista: `['Id', 'Nombre', 'Apellido', 'Email', 'Sueldo']`. El lector no decide por sí solo que deba saltarse la cabecera.

Si no la quieres procesar como un empleado, puedes recogerla con `next(lector, None)` antes del bucle. El segundo argumento evita un error si el archivo está vacío.

### 9.2. DictReader utiliza la cabecera como claves

```python
import csv

with open("empleados.csv", "r", encoding="utf-8", newline="") as fichero:
    lector = csv.DictReader(fichero, delimiter=",")
    for empleado in lector:
        identificador = int(empleado["Id"])
        sueldo = float(empleado["Sueldo"])
        print(identificador, empleado["Nombre"], sueldo)
```

Salida:

```text
1 Juan 47000.0
2 Maria 62000.0
3 Pedro 52000.0
4 Laura 69000.0
```

`DictReader` toma la primera fila como cabecera cuando no le proporcionas otros nombres. El resto de registros son diccionarios. Las claves distinguen mayúsculas: `Id` no equivale a `ID`.

| Con reader | Con DictReader |
|---|---|
| `fila[1]` | `empleado["Nombre"]` |
| Importa recordar el orden. | Importa conocer la cabecera exacta. |
| La cabecera se recibe como otra fila. | La cabecera se usa para nombrar campos. |

`newline=""` deja al módulo CSV gestionar los saltos de línea del formato. Se usa tanto al leer como al escribir. La codificación y el delimitador son decisiones diferentes.

### 9.3. Convertir antes de calcular

La cadena `"47000"` sigue siendo texto hasta que la conviertes. Para sumar sueldos utiliza `float`, `int` o el tipo que corresponda. Para identificadores como `00132`, quizá quieras conservar texto para mantener los ceros iniciales.

Con los cuatro registros actuales, la suma de sueldos es `230000` y la media es `57500`. Los sueldos iguales o superiores a `60000` corresponden a Maria y Laura. Son resultados de comprobación de este archivo, no condiciones universales de un CSV.

Para importes de dinero que exijan exactitud decimal, una ampliación útil es `decimal.Decimal` a partir del texto de origen. Los `float` de los ejemplos son adecuados para aprender el recorrido, pero algunos decimales no tienen representación binaria exacta.

## 10. Escribir CSV con writer y DictWriter

**Fuente:** `Ejemplo16_CSV/escritura.py`.

La profesora crea dos archivos con los mismos cinco productos. Uno se escribe pasando listas y otro, diccionarios. Esta versión guarda ambos como copias de práctica:

```python
import csv
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
cabeceras = ["ID", "Descripcion", "Precio"]
productos = [
    [1, "Pantalla", 129.50],
    [2, "Teclado", 49.95],
    [3, "Raton", 18],
    [4, "Scanner", 450],
    [5, "Impresora", 89.90],
]

with (carpeta / "productos_listas.csv").open(
    "w", encoding="utf-8", newline=""
) as fichero:
    escritor = csv.writer(fichero, delimiter=",")
    escritor.writerow(cabeceras)
    escritor.writerows(productos)

with (carpeta / "productos_diccionarios.csv").open(
    "w", encoding="utf-8", newline=""
) as fichero:
    escritor = csv.DictWriter(fichero, fieldnames=cabeceras)
    escritor.writeheader()
    for codigo, descripcion, precio in productos:
        escritor.writerow({
            "ID": codigo,
            "Descripcion": descripcion,
            "Precio": precio,
        })

print("Se han escrito dos CSV con cinco productos cada uno.")
```

| Método | Qué recibe o hace |
|---|---|
| `writerow(...)` | Escribe una fila. |
| `writerows(...)` | Escribe una colección de filas. |
| `DictWriter(..., fieldnames=...)` | Establece los nombres y el orden de columnas. |
| `writeheader()` | Escribe la fila de cabecera de un `DictWriter`. |

En el archivo se verá `129.5` o `89.9`, no necesariamente `129.50` y `89.90`: convertir un número a texto no conserva automáticamente un formato visual de dos decimales. Si necesitas ese formato, debes prepararlo explícitamente, por ejemplo `f"{precio:.2f}"`.

Los `productos.csv` y `productos2.csv` aportados contienen los mismos registros. Abrirlos con `w` volvería a escribirlos desde cero; por eso los ejemplos adaptados usan otros nombres.

## 11. XML: árboles, elementos y atributos

**Fuentes:** `Ejemplo17_XML/leer_xml.py` y `empleados.xml`.

XML representa información mediante etiquetas anidadas. En el documento de clase la raíz es `empleados`; contiene elementos `empleado`, y cada empleado contiene sus campos.

```xml
<empleados>
  <empleado>
    <id>00132</id>
    <nombre>Antonio Lopez</nombre>
    <sueldo moneda="euros">45000</sueldo>
  </empleado>
</empleados>
```

| Expresión de ElementTree | En el elemento sueldo |
|---|---|
| `.tag` | `"sueldo"`: nombre de la etiqueta. |
| `.text` | `"45000"`: texto contenido. |
| `.attrib` | `{"moneda": "euros"}`: atributos de la etiqueta. |
| `.get("moneda")` | Consulta un atributo por nombre. |

`moneda` es un atributo XML de la etiqueta, no un elemento hijo. La palabra «atributo» aquí describe una parte del formato XML; la notación `.tag` o `.text` también son atributos de los objetos Python que representan esos elementos.

### 11.1. Leer el documento de clase

```python
import xml.etree.ElementTree as ET

arbol = ET.parse("empleados.xml")
raiz = arbol.getroot()
print("Raíz:", raiz.tag)

for empleado in raiz.findall("empleado"):
    print("Empleado:")
    for campo in empleado:
        if campo.tag == "sueldo":
            print(campo.tag, campo.text, campo.get("moneda"))
        else:
            print(campo.tag, campo.text)
```

El original usa el alias `xmlet`; aquí se utiliza `ET`. El alias es un nombre elegido con `as`, no una biblioteca diferente.

Se muestran dos empleados: Antonio Lopez, con sueldo `45000` en euros, y Luis Sanchez, con `60000` en dólares. No tendría sentido sumar esos sueldos como si fueran una única moneda sin realizar antes la transformación adecuada.

### 11.2. Documento completo y nodo individual

`parse` entrega un `ElementTree`, que representa el documento. `getroot()` obtiene su elemento raíz. `findall("empleado")` busca los hijos que coinciden con ese camino; no significa «encontrar cualquier etiqueta a cualquier profundidad».

Para una búsqueda a distintas profundidades se utiliza, por ejemplo, `.findall(".//empleado")`. Cuando conoces la estructura, un camino concreto suele expresar mejor lo que esperas.

Los textos XML no se convierten automáticamente a números. `float(campo.text)` puede convertir un sueldo, pero debes atender los casos de texto ausente o inválido. `elemento.attrib["moneda"]` produce `KeyError` si falta la clave; `.get("moneda")` devuelve `None` por defecto.

## 12. Crear y guardar un empleado en XML

**Fuente:** `Ejemplo17_XML/escribir_xml.py`.

El programa carga el árbol original, construye un nuevo empleado, lo añade a la raíz y guarda el resultado en otro archivo. La versión de estudio mantiene esos pasos:

```python
import xml.etree.ElementTree as ET
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
arbol = ET.parse("empleados.xml")
raiz = arbol.getroot()

nuevo = ET.Element("empleado")
ET.SubElement(nuevo, "id").text = "00134"
ET.SubElement(nuevo, "nombre").text = "Pepito Perez"
ET.SubElement(nuevo, "email").text = "pepito@example.com"
ET.SubElement(nuevo, "dpto").text = "Contabilidad"
ET.SubElement(nuevo, "sueldo", {"moneda": "libras"}).text = "53000"
raiz.append(nuevo)

ET.indent(arbol, space="  ")
destino = carpeta / "empleados_ampliados.xml"
arbol.write(destino, encoding="utf-8", xml_declaration=True, method="xml")

print("Empleados guardados:", len(raiz.findall("empleado")))
```

Salida: `Empleados guardados: 3`.

| Instrucción | Efecto |
|---|---|
| `ET.Element("empleado")` | Crea un nodo sin añadirlo aún al documento original. |
| `ET.SubElement(nuevo, "nombre")` | Crea un hijo dentro del nuevo empleado. |
| `.text = "..."` | Asigna su contenido textual. |
| `raiz.append(nuevo)` | Incorpora el nuevo empleado al árbol. |
| `arbol.write(...)` | Serializa el árbol y escribe el archivo. |

Modificar el árbol en memoria no cambia el archivo de origen hasta que escribes el resultado. `.text` debe recibir texto, no un entero como `53000` sin comillas.

**Aclaración al original:** `method=""` no provocó un error en la versión de Python utilizada para comprobarlo: se trató como el método predeterminado XML. En los apuntes se utiliza `method="xml"` para expresar la intención de forma clara. No se identifica como un fallo que no se ha producido.

El archivo `empleados_2.xml` de la carpeta ya contiene el tercer empleado. La reescritura con ElementTree puede cambiar la presentación y no conserva necesariamente comentarios o la declaración de tipo de documento del original; no es una copia textual idéntica.

Si siempre cargas el original de dos empleados, obtendrás tres al guardar. Si cargas repetidamente el archivo ampliado y añades el mismo identificador, producirás duplicados salvo que compruebes antes su existencia. XML no impone por sí solo que `id` sea único.

## 13. JSON: sintaxis y correspondencia con Python

**Fuente:** `Ejemplo18_JSON/tipos_json.py` y primeras operaciones de `metodos_json.py`.

JSON es un formato de intercambio de datos. Se parece a algunos literales de Python, pero tiene sus propias reglas.

```json
{
  "nombre": "Ana",
  "edad": 30,
  "activa": true,
  "observaciones": null,
  "cursos": ["Python", "Análisis de datos"]
}
```

| En JSON | En Python al cargar |
|---|---|
| Objeto `{...}` | `dict`. |
| Array `[...]` | `list`. |
| Cadena con comillas dobles | `str`. |
| Número entero | Habitualmente `int`. |
| Número con decimales o exponente | Habitualmente `float`. |
| `true`, `false` | `True`, `False`. |
| `null` | `None`. |

Un array puede contener objetos, otros arrays y distintos tipos de valores. Un objeto JSON utiliza nombres de propiedad escritos como cadenas con comillas dobles. La notación científica es válida; los literales hexadecimales, octales y binarios de Python no son números JSON válidos.

### 13.1. Correcciones de tipos_json.py

El archivo sirve como muestra de formas, pero no se puede ejecutar completo como Python tal como está:

- Usa `true` y `false` como si fueran nombres de Python; la primera aparición provoca `NameError`.
- Las formas `0x11`, `0o11` y `0b11` son literales de Python, no sintaxis numérica de JSON.
- Escribir un diccionario como expresión aislada en un `.py` no lo guarda automáticamente ni lo imprime.

Si escribes datos directamente en Python, usa `True`, `False` y `None`, y después serializa con `json.dumps`. Si escribes JSON dentro de una cadena, utiliza su sintaxis y pásala a `json.loads`.

Un número de Python escrito como `0x11` puede serializarse como su valor decimal `17`. Eso no significa que JSON admita el texto `0x11`.

## 14. Dumps, loads, dump y load

**Fuente principal:** `Ejemplo18_JSON/metodos_json.py`. La lectura y escritura de archivos JSON es una ampliación práctica del mismo mecanismo.

| Función | Recibe | Entrega o hace |
|---|---|---|
| `json.dumps(dato)` | Un dato Python serializable. | Devuelve un `str` con JSON. |
| `json.loads(texto)` | Un texto con JSON. | Devuelve su representación en Python. |
| `json.dump(dato, fichero)` | Dato Python y archivo abierto para escribir. | Escribe el JSON. |
| `json.load(fichero)` | Archivo abierto para leer. | Lee e interpreta el JSON. |

La `s` ayuda a recordar la variante que trabaja con un texto en memoria. `dumps` no crea un archivo por sí sola; `loads` no recibe un nombre de archivo para abrirlo.

### 14.1. Los tipos cambian al interpretar el contenido

```python
import json

print(json.dumps(True))
print(json.dumps(None))
print(json.dumps(["a", "b", "c"]))

numero = json.loads("1234.56")
texto = json.loads('"Esto es una prueba"')
lista = json.loads('[1, 2.5, true, null, ["a", "b", "c"]]')
persona = json.loads('{"nombre": "Anabel", "edad": 53}')

print(numero, type(numero).__name__)
print(texto, type(texto).__name__)
print(lista)
print(type(persona).__name__, persona["nombre"])
print(json.dumps({"decimal": 0x11}))
```

Resultados:

```text
true
null
["a", "b", "c"]
1234.56 float
Esto es una prueba str
[1, 2.5, True, None, ['a', 'b', 'c']]
dict Anabel
{"decimal": 17}
```

Para interpretar una cadena JSON que contenga texto necesitas también las comillas del propio valor JSON: `'"Esto es una prueba"'`. En cambio, `"1234.56"` contiene un número JSON y se convierte en `float`.

### 14.2. Guardar y recuperar un archivo

```python
import json
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
ruta = carpeta / "proyecto.json"
proyecto = {
    "titulo": "Revisión editorial",
    "pendiente": True,
    "etiquetas": ["entrevista", "revisión"],
}

with ruta.open("w", encoding="utf-8") as fichero:
    json.dump(proyecto, fichero, ensure_ascii=False, indent=2)

with ruta.open("r", encoding="utf-8") as fichero:
    recuperado = json.load(fichero)

print(recuperado["titulo"])
print(type(recuperado["pendiente"]).__name__)
```

`ensure_ascii=False` permite conservar caracteres como tildes en la representación, e `indent=2` mejora la presentación. No cambian el significado de los datos. Escapar una tilde con `\u...` también puede ser una representación JSON válida del mismo texto.

No debes añadir varios documentos JSON independientes al mismo archivo con sucesivas llamadas a `dump` en modo `a` y esperar que `load` los interprete como uno. Para varios registros puedes guardar una lista; otra opción específica para registros por línea es JSON Lines, explicada como ampliación en el apartado 22.

Una entrada con sintaxis JSON incorrecta puede producir `json.JSONDecodeError`. `loads` interpreta datos; no utiliza `eval` para ejecutar código Python.

## 15. Convertir objetos propios a JSON y recuperarlos

**Fuentes:** segunda parte de `metodos_json.py` y `encoder_decoder.py`.

Una instancia de tu clase `Persona` no se convierte automáticamente a JSON con el codificador predeterminado. Necesitas decidir qué datos la representan. Los tipos básicos admitidos pueden combinarse en listas y diccionarios.

La operación de convertir datos a una representación guardable se llama **serializar**. Interpretar esa representación es **deserializar**. Recuperar un diccionario no implica recuperar automáticamente una instancia de tu clase.

### 15.1. default y object_hook

`default` permite indicar cómo convertir objetos que el codificador no sabe representar. `object_hook` recibe los diccionarios decodificados y permite transformarlos.

Esta adaptación emplea métodos estáticos reales y una marca de tipo para distinguir a las personas de otros diccionarios:

```python
import json

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    @staticmethod
    def encode(objeto):
        if isinstance(objeto, Persona):
            return {
                "__tipo__": "Persona",
                "nombre": objeto.nombre,
                "edad": objeto.edad,
            }
        raise TypeError(f"No se puede convertir {type(objeto).__name__}")

    @staticmethod
    def decode(datos):
        if datos.get("__tipo__") == "Persona":
            return Persona(datos["nombre"], datos["edad"])
        return datos

    def __str__(self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}"

persona = Persona("Juan", 27)
texto = json.dumps(persona, default=Persona.encode, ensure_ascii=False)
recuperada = json.loads(texto, object_hook=Persona.decode)

print(texto)
print(recuperada)
print(type(recuperada).__name__)
```

Salida:

```text
{"__tipo__": "Persona", "nombre": "Juan", "edad": 27}
Nombre: Juan, Edad: 27
Persona
```

`__str__` define el texto que se muestra al usar `print` sobre esa persona. Sin él, la representación habitual de la instancia no enumera automáticamente sus atributos.

**Aclaración al original:** el comentario llama «estático» a un método que no lleva `@staticmethod`. En el uso concreto `Persona.encode`, la función puede pasarse como callback; el comentario no equivale al decorador. La adaptación añade `@staticmethod` para expresar que estos métodos no reciben `self` implícitamente.

`objeto.__dict__` del original entrega el diccionario de atributos de esas instancias. En estos apuntes se construye un diccionario explícito: así puedes elegir campos y nombres, y no dependes de que cualquier objeto tenga `__dict__` ni de su estructura interna.

La marca `__tipo__` es una decisión de nuestro formato. No es una instrucción especial de JSON. Incluso con ella debes comprobar las claves y valores si los datos pueden venir de otras fuentes.

### 15.2. Subclases de JSONEncoder y JSONDecoder

El otro archivo intenta agrupar la conversión en clases especializadas. Esta versión mantiene esa intención usando un hook que recibe diccionarios:

```python
import json

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

class PersonaEncoder(json.JSONEncoder):
    def default(self, objeto):
        if isinstance(objeto, Persona):
            return {"__tipo__": "Persona", "nombre": objeto.nombre, "edad": objeto.edad}
        return super().default(objeto)

class PersonaDecoder(json.JSONDecoder):
    def __init__(self, **opciones):
        super().__init__(object_hook=self.reconstruir, **opciones)

    def reconstruir(self, datos):
        if datos.get("__tipo__") == "Persona":
            return Persona(datos["nombre"], datos["edad"])
        return datos

texto = json.dumps(Persona("Juan", 27), cls=PersonaEncoder)
persona = json.loads(texto, cls=PersonaDecoder)
print(persona.nombre, persona.edad)
```

Salida: `Juan 27`.

En este ejemplo se usa el decoder con sus opciones normales, sin pasarle otro `object_hook` que compita con el que fija la clase.

### 15.3. Qué ocurre realmente en encoder_decoder.py

Se ha ejecutado el original con su persona de prueba y funciona para ese caso sencillo. Sus límites son importantes:

- `PersonaEncoder.default` imprime un mensaje si recibe otro tipo, pero después devuelve `None` implícitamente. Eso puede acabar convirtiendo un objeto no admitido en `null`. Delegar en `super().default` conserva el error correspondiente para tipos no soportados.
- El decoder original sobrescribe `decode` y, desde él, llama a otro `json.loads` sin su hook. Ese recorrido recibe texto y construye una persona para el objeto superior del ejemplo.
- Al mismo tiempo registra ese mismo método como `object_hook`, aunque un hook recibe diccionarios, no el texto JSON completo. Ese registro no es el que reconstruye la persona en el recorrido probado.

La adaptación separa los papeles: el decoder normal interpreta el texto y un hook independiente transforma los diccionarios que corresponden a personas. Un hook se aplica también a objetos JSON anidados; no debes convertir a `Persona` cualquier diccionario sin distinguir su estructura.

El problema no se resuelve afirmando que «todas las clases son serializables» o que «ninguna lo es»: necesitas una representación y una estrategia de conversión para tus objetos concretos.

## 16. SQLite: conexión, tabla y cursor

**Fuentes:** `Ejemplo19_sqlite3/crear_estructura.py` y `tienda.db`.

SQLite permite utilizar una base de datos sin administrar un servidor separado para estos ejemplos. El módulo `sqlite3` está disponible en las instalaciones habituales de Python; si una distribución no lo incluye, habría que resolver esa instalación concreta.

| Elemento | Función |
|---|---|
| Archivo `.db` | Conserva la base local. La extensión no es una orden SQL. |
| Conexión | Abre la comunicación con la base. |
| Cursor | Ejecuta instrucciones y permite recoger resultados. |
| Tabla | Organiza registros en columnas. |
| SQL | Lenguaje de creación, consulta y modificación de datos. |

Una conexión SQLite puede crear el archivo si no existe; no crea automáticamente cualquier tabla que vayas a consultar. Tampoco crea directorios padres ausentes por el simple hecho de indicar una ruta.

### 16.1. Crear la estructura en una base de práctica

```python
import sqlite3
from pathlib import Path

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
conexion = sqlite3.connect(carpeta / "estructura_tienda.db")

try:
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS PRODUCTOS (
            codigo INTEGER PRIMARY KEY,
            descripcion TEXT,
            precio REAL
        )
    """)
    conexion.commit()
    cursor.execute("PRAGMA table_info(PRODUCTOS)")
    print([columna[1] for columna in cursor.fetchall()])
finally:
    conexion.close()
```

Salida: `['codigo', 'descripcion', 'precio']`.

| Declaración | Significado para el ejemplo |
|---|---|
| `codigo INTEGER PRIMARY KEY` | Identificador entero que no se puede repetir. |
| `descripcion TEXT` | Texto descriptivo. |
| `precio REAL` | Número de punto flotante. |
| `IF NOT EXISTS` | Evita intentar crear de nuevo una tabla con ese nombre. |

`IF NOT EXISTS` no comprueba que una tabla existente tenga la estructura que deseas ni evita duplicar filas en un `INSERT`. La validación del esquema es otro paso.

El tipo `REAL` tiene las limitaciones de precisión de los números de punto flotante. Para importes exactos, una alternativa de diseño es almacenar céntimos enteros y definir claramente la unidad.

## 17. CRUD y consultas del ejemplo 19

CRUD resume las cuatro operaciones habituales sobre registros:

| Letra | Operación | SQL |
|---|---|---|
| C | Crear un registro. | `INSERT`. |
| R | Leer registros. | `SELECT`. |
| U | Actualizar registros. | `UPDATE`. |
| D | Eliminar registros. | `DELETE`. |

La creación de la tabla utiliza `CREATE TABLE`; en esta sigla, «crear» suele referirse a insertar los datos de un registro.

### 17.1. Execute, executemany y recogida de resultados

`execute` ejecuta una instrucción con un juego de parámetros. `executemany` repite una instrucción parametrizada para varios juegos de valores.

Después de un `SELECT`, `fetchall()` devuelve las filas restantes como una lista de tuplas en estos ejemplos. `fetchone()` devuelve una fila o `None` si ya no hay una disponible. Consultar no devuelve automáticamente una instancia de `Producto`.

El siguiente bloque es autónomo y utiliza una base nueva **en memoria**: al cerrar se pierde. Así se puede repetir sin tocar `tienda.db` ni duplicar datos de una ejecución anterior.

```python
import sqlite3

conexion = sqlite3.connect(":memory:")
try:
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE PRODUCTOS (
            codigo INTEGER PRIMARY KEY,
            descripcion TEXT,
            precio REAL
        )
    """)

    cursor.execute(
        "INSERT INTO PRODUCTOS VALUES (?, ?, ?)",
        (1, "Pantalla", 89.95),
    )
    productos = [
        (2, "Teclado", 29.50),
        (3, "Raton", 15),
        (4, "Impresora", 67.50),
    ]
    cursor.executemany("INSERT INTO PRODUCTOS VALUES (?, ?, ?)", productos)

    cursor.execute("SELECT * FROM PRODUCTOS WHERE precio < ? ORDER BY codigo", (50,))
    print("Menos de 50:", cursor.fetchall())

    cursor.execute("SELECT precio FROM PRODUCTOS WHERE descripcion = ?", ("Impresora",))
    fila = cursor.fetchone()
    if fila is not None:
        nuevo_precio = fila[0] * 1.10
        cursor.execute(
            "UPDATE PRODUCTOS SET precio = ? WHERE descripcion = ?",
            (nuevo_precio, "Impresora"),
        )

    cursor.execute("UPDATE PRODUCTOS SET descripcion = upper(descripcion)")
    cursor.execute("DELETE FROM PRODUCTOS WHERE precio > ?", (50,))
    conexion.commit()

    cursor.execute("SELECT * FROM PRODUCTOS ORDER BY codigo")
    print("Resultado final:", cursor.fetchall())
except sqlite3.Error:
    conexion.rollback()
    raise
finally:
    conexion.close()
```

Salida:

```text
Menos de 50: [(2, 'Teclado', 29.5), (3, 'Raton', 15.0)]
Resultado final: [(2, 'TECLADO', 29.5), (3, 'RATON', 15.0)]
```

### 17.2. Todas las búsquedas del original

Estas instrucciones expresan las consultas que aparecen en `crud.py`. Las búsquedas se realizan antes de convertir los nombres a mayúsculas y antes del borrado.

| Necesidad | SQL o patrón | Resultado con los cuatro productos iniciales |
|---|---|---|
| Todos los productos. | `SELECT * FROM PRODUCTOS` | Los cuatro registros; sin `ORDER BY` no se promete un orden. |
| Precio menor que 50. | `WHERE precio < ?`, parámetro `50` | Teclado y Raton. |
| Descripción exacta. | `WHERE descripcion = ?`, parámetro `Impresora` | Impresora, precio `67.5`. |
| Precio ascendente. | `ORDER BY precio` | Raton, Teclado, Impresora, Pantalla. |
| Precio descendente. | `ORDER BY precio DESC` | Pantalla, Impresora, Teclado, Raton. |
| Empieza por R. | `WHERE descripcion LIKE ?`, parámetro `R%` | Raton. |
| Contiene e y vale menos de 50. | `WHERE descripcion LIKE ? AND precio < ?`, parámetros `%e%`, `50` | Teclado. |

`%` representa una secuencia de caracteres en un patrón `LIKE`; `_` representa uno. La sensibilidad a mayúsculas depende del motor y de su configuración: no deduzcas una regla universal a partir de este conjunto de datos.

El original consulta los nombres de columna mediante `SELECT name FROM PRAGMA_TABLE_INFO('PRODUCTOS')`. La adaptación utiliza `PRAGMA table_info(PRODUCTOS)` y recoge el nombre de cada columna. Son formas de inspeccionar la estructura, no consultas a los productos vendidos.

### 17.3. Parámetros: el signo ? no se sustituye con una f-string

En SQLite:

```text
cursor.execute(
    "SELECT * FROM PRODUCTOS WHERE descripcion = ?",
    ("Impresora",)
)
```

El segundo argumento contiene los valores, separados de la instrucción SQL. La coma de `("Impresora",)` crea una tupla de un elemento; `("Impresora")` sería simplemente una cadena.

Las consultas parametrizadas permiten que el conector trate los valores como datos. No construyas una consulta interpolando directamente el texto de un usuario. Los parámetros se utilizan para valores, no para sustituir libremente nombres de tablas o columnas.

### 17.4. Seguir las modificaciones

La impresora pasa de `67.50` a aproximadamente `74.25` al aumentar un 10 %. Después todos los nombres se convierten a mayúsculas y se borran los productos de precio superior a `50`. La pantalla y la impresora desaparecen; quedan teclado y ratón.

Se ha abierto `tienda.db` solo para consultar su estado: actualmente contiene los registros `(2, 'TECLADO', 29.5)` y `(3, 'RATON', 15.0)`. Coincide con el resultado final del recorrido de clase.

Un `UPDATE` o un `DELETE` sin `WHERE` afecta a todas las filas que alcance la instrucción. En el original, convertir todas las descripciones a mayúsculas es intencionado.

## 18. Transacciones, repeticiones y control de errores

### 18.1. Commit y rollback

Una transacción permite agrupar cambios para confirmarlos o deshacer los que siguen pendientes. En los ejemplos se utiliza `commit()` para confirmar inserciones, actualizaciones y borrados; `rollback()` permite revertir cambios no confirmados.

Un `SELECT` ordinario no necesita que añadas un `commit` para «guardar su resultado». El comportamiento de inicio de transacciones y autocommit depende del motor y la configuración; en estos bloques se hacen explícitos los cierres de los grupos de modificaciones.

```python
import sqlite3

conexion = sqlite3.connect(":memory:")
try:
    cursor = conexion.cursor()
    cursor.execute("CREATE TABLE prueba (id INTEGER PRIMARY KEY, nombre TEXT)")
    cursor.execute("INSERT INTO prueba VALUES (?, ?)", (1, "Original"))
    conexion.commit()

    try:
        cursor.execute("INSERT INTO prueba VALUES (?, ?)", (2, "Pendiente"))
        cursor.execute("INSERT INTO prueba VALUES (?, ?)", (1, "Repetido"))
        conexion.commit()
    except sqlite3.IntegrityError:
        conexion.rollback()
        print("Se ha deshecho el grupo de cambios pendientes.")

    cursor.execute("SELECT * FROM prueba ORDER BY id")
    print(cursor.fetchall())
finally:
    conexion.close()
```

Salida:

```text
Se ha deshecho el grupo de cambios pendientes.
[(1, 'Original')]
```

El registro `2` no queda guardado porque formaba parte del grupo que se deshizo. El registro `1` original ya se había confirmado.

**Aclaración útil:** `with conexion:` en `sqlite3` puede gestionar confirmación y reversión de la transacción, pero no sustituye automáticamente a `conexion.close()`. El contexto de una conexión SQLite y el contexto de un archivo no tienen exactamente el mismo comportamiento de cierre.

### 18.2. Por qué el CRUD original falla si se repite

`crear_estructura.py` tolera que la tabla exista. `crud.py`, en cambio, intenta insertar siempre los mismos códigos. Tras una ejecución completa ya existen `2` y `3`. En una segunda ejecución se produce `sqlite3.IntegrityError` por la clave primaria repetida.

Se ha comprobado esa segunda ejecución en una copia de práctica. No se ha repetido sobre tu base original.

Las opciones dependen del objetivo:

- Para aprender, empezar con una base en memoria nueva hace el recorrido reproducible.
- Para una aplicación, comprobar qué significa «ya existe» y decidir si rechazar, actualizar o ignorar el registro.
- Para una carga de datos, definir una clave estable y una política de repetición.

Añadir `IF NOT EXISTS` a la creación de tablas no resuelve las repeticiones de registros. Tampoco conviene ocultar toda repetición sin entender si son datos nuevos o un error de entrada.

### 18.3. Fetchone puede no encontrar nada

En el original se accede a `dato[0]` tras buscar la impresora. Eso funciona con la tabla recién cargada, pero una búsqueda sin resultado devuelve `None`. Debes comprobarlo antes de indexar si el registro puede no existir.

Los resultados también se consumen: después de `fetchall()` no quedan esas mismas filas disponibles para otro `fetchone()` sin volver a ejecutar la consulta. Este cursor es un objeto de resultados de base de datos, diferente de la posición de lectura de un archivo de texto.

## 19. MySQL y sus dos conectores

**Fuentes:** `Ejemplo20_mysql/prueba.py` y `crud.py`.

MySQL funciona como un servidor al que el programa se conecta. Instalar un paquete Python no instala automáticamente el servidor ni crea sus bases, usuarios o tablas.

| Necesidad | SQLite de clase | MySQL de clase |
|---|---|---|
| Ubicación | Un archivo local o memoria. | Un servidor local o remoto. |
| Conector Python | `sqlite3`. | `mysql.connector` o `pymysql`. |
| Datos de conexión | Ruta de la base. | Servidor, puerto, usuario, contraseña y base. |
| Parámetros en consultas del ejemplo | `?`. | `%s` en los conectores mostrados. |
| ¿Copiar tienda.db crea la base MySQL? | No corresponde. | No; son sistemas y formatos distintos. |

### 19.1. Qué hacen realmente los archivos

`prueba.py` utiliza **PyMySQL** para consultar el catálogo `information_schema`. Ese catálogo describe estructuras del servidor; no equivale a la base de productos de tu aplicación. La instrucción `SHOW FULL TABLES FROM information_schema` enumera sus tablas y tipos.

`crud.py` utiliza **MySQL Connector/Python** para conectarse a una base de ejemplo llamada `cetelem`, listar tablas con `SHOW TABLES` y consultar `PRODUCTOS`. Aunque el archivo se llame CRUD, el código disponible no implementa inserciones, actualizaciones ni borrados: contiene consultas.

Las bibliotecas son alternativas; no hay que instalar ambas para ejecutar un script que solo utiliza una. Los comandos de instalación se ejecutan en terminal:

```bash
python3 -m pip install mysql-connector-python
```

Para el otro conector:

```bash
python3 -m pip install PyMySQL
```

Son instrucciones de preparación para tu entorno, no acciones que hayan sido ejecutadas para redactar estos apuntes.

### 19.2. Ejemplo adaptado con Connector/Python

**Requiere servidor MySQL y configuración propia.** Las variables de entorno `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD` y `MYSQL_DATABASE` deben estar configuradas con tus datos; `MYSQL_PORT` es opcional. Se usan para no copiar las credenciales de clase dentro de los apuntes.

```python
import os
import mysql.connector

conexion = None
cursor = None
try:
    conexion = mysql.connector.connect(
        host=os.environ["MYSQL_HOST"],
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
    )
    cursor = conexion.cursor()
    cursor.execute("SHOW TABLES")
    print("Tablas:", cursor.fetchall())

    cursor.execute("SELECT * FROM PRODUCTOS WHERE precio < %s", (50,))
    print("Productos:", cursor.fetchall())
except KeyError as error:
    print("Falta configurar la variable:", error)
except ValueError:
    print("El puerto debe ser un entero.")
except mysql.connector.Error as error:
    print("Error de MySQL:", error)
finally:
    if cursor is not None:
        cursor.close()
    if conexion is not None:
        conexion.close()
```

La tabla y sus columnas deben existir en la base indicada. Un ejemplo que conecta no demuestra por sí solo que cualquier `SELECT` posterior vaya a ser válido.

El marcador `%s` se pasa al conector con la tupla de parámetros. No se sustituye utilizando el operador `%` de Python ni se encierra entre comillas SQL por anticipado.

### 19.3. Correspondencia con PyMySQL

La llamada del original utiliza `passwd` y `db` como nombres de argumentos. En el ejemplo adaptado se muestran `password` y `database` para que su papel resulte claro:

```python
import os
import pymysql

conexion = None
try:
    conexion = pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
        charset="utf8mb4",
    )
    with conexion.cursor() as cursor:
        cursor.execute("SHOW TABLES")
        for tabla in cursor.fetchall():
            print(tabla)
except KeyError as error:
    print("Falta configurar la variable:", error)
except ValueError:
    print("El puerto debe ser un entero.")
except pymysql.Error as error:
    print("Error de MySQL:", error)
finally:
    if conexion is not None:
        conexion.close()
```

En `prueba.py` se cierra el cursor, pero no hay un cierre explícito de la conexión; la adaptación añade ese cierre. Si introdujeras modificaciones, necesitarías gestionar su confirmación y reversión según la transacción configurada, como ya has visto conceptualmente con SQLite.

**Comprobación de estos apuntes:** se han revisado la sintaxis y la documentación de los conectores. No se ha establecido ninguna conexión con el servidor de clase ni se ha probado MySQL contra una base externa. Los ejemplos locales de texto, CSV, XML, JSON y SQLite sí se pueden comprobar sin ese servicio.

## 20. Caso completo: CSV a SQLite y JSON

**Ampliación práctica.** Este caso reúne lo aprendido y conecta con análisis de datos, Power BI e importaciones para aplicaciones.

Objetivo: leer los empleados del CSV, comprobar las columnas necesarias, convertir identificadores y sueldos, introducirlos en una tabla, consultar los sueldos de al menos `60000` y exportar esa selección a JSON.

La base se crea en memoria para que puedas repetir el caso; el JSON se guarda en la carpeta de práctica. No se modifica el CSV.

```python
import csv
import json
import math
import sqlite3
from pathlib import Path

registros = []
with open("empleados.csv", "r", encoding="utf-8", newline="") as fichero:
    lector = csv.DictReader(fichero)
    necesarias = {"Id", "Nombre", "Apellido", "Sueldo"}
    if not necesarias.issubset(lector.fieldnames or []):
        raise ValueError("El CSV no contiene todas las columnas necesarias.")

    for numero, empleado in enumerate(lector, start=2):
        try:
            identificador = int(empleado["Id"])
            sueldo = float(empleado["Sueldo"])
        except (TypeError, ValueError) as error:
            raise ValueError(f"Datos numéricos inválidos en la fila {numero}.") from error
        if identificador <= 0 or not math.isfinite(sueldo) or sueldo < 0:
            raise ValueError(f"Identificador o sueldo fuera de las reglas en la fila {numero}.")
        nombre_base = (empleado["Nombre"] or "").strip()
        apellido = (empleado["Apellido"] or "").strip()
        if not nombre_base or not apellido:
            raise ValueError(f"Faltan nombre o apellido en la fila {numero}.")
        nombre = f"{nombre_base} {apellido}"
        registros.append((identificador, nombre, sueldo))

conexion = sqlite3.connect(":memory:")
try:
    cursor = conexion.cursor()
    cursor.execute("CREATE TABLE empleados (id INTEGER PRIMARY KEY, nombre TEXT, sueldo REAL)")
    cursor.executemany("INSERT INTO empleados VALUES (?, ?, ?)", registros)
    conexion.commit()

    cursor.execute("SELECT id, nombre, sueldo FROM empleados WHERE sueldo >= ? ORDER BY id", (60000,))
    seleccion = [
        {"id": fila[0], "nombre": fila[1], "sueldo": fila[2]}
        for fila in cursor.fetchall()
    ]
except sqlite3.Error:
    conexion.rollback()
    raise
finally:
    conexion.close()

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
with (carpeta / "empleados_seleccionados.json").open("w", encoding="utf-8") as fichero:
    json.dump(seleccion, fichero, ensure_ascii=False, indent=2, allow_nan=False)

print("Registros leídos:", len(registros))
print("Registros exportados:", len(seleccion))
print([empleado["nombre"] for empleado in seleccion])
```

Salida con el CSV actual:

```text
Registros leídos: 4
Registros exportados: 2
['Maria Rodriguez', 'Laura Arias']
```

Los datos pasan por tres representaciones: cadenas del CSV, valores tipados en Python y registros consultables en SQL. Al exportar se vuelven a serializar como JSON.

`allow_nan=False` evita escribir extensiones numéricas como `NaN` o infinito, que no pertenecen al JSON estándar. El bloque comprueba además, antes de almacenar, que el sueldo es finito y no negativo, que el identificador es positivo y que nombre y apellido no están vacíos. Son reglas elegidas para esta práctica, además de las conversiones de tipo.

Este caso detiene la carga ante una conversión inválida; no descarta silenciosamente filas. El número empieza en `2` porque el primer registro de datos viene después de la cabecera. Si hay saltos de línea dentro de campos entrecomillados, el número de registro no coincide necesariamente con una línea física del archivo.

## 21. Aplicaciones a tus proyectos y al examen final

### 21.1. Guardar alumnos sin guardar cálculos redundantes

En tu `wxamenfinal.py` tienes una clase `Alumno`, una lista de notas, el cálculo de promedio y el estado de aprobado o suspenso. Está bien conectado con POO y excepciones. El paso natural de esta unidad es guardar los datos básicos y reconstruirlos al abrir el programa.

La siguiente ampliación no modifica tu examen. Guarda nombre y notas en JSON y recalcula la media al recuperar:

```python
import json
from pathlib import Path

class Alumno:
    def __init__(self, nombre, notas):
        self.nombre = nombre
        self.notas = notas

    def promedio(self):
        if not self.notas:
            return None
        return sum(self.notas) / len(self.notas)

carpeta = Path("practica_modulo6")
carpeta.mkdir(exist_ok=True)
ruta = carpeta / "alumnos.json"
alumnos = [Alumno("Ana", [7, 5.5, 8]), Alumno("Marta", [])]
datos = [{"nombre": alumno.nombre, "notas": alumno.notas} for alumno in alumnos]

with ruta.open("w", encoding="utf-8") as fichero:
    json.dump(datos, fichero, ensure_ascii=False, indent=2)

with ruta.open("r", encoding="utf-8") as fichero:
    datos_recuperados = json.load(fichero)

recuperados = [Alumno(dato["nombre"], dato["notas"]) for dato in datos_recuperados]
for alumno in recuperados:
    media = alumno.promedio()
    if media is None:
        print(f"{alumno.nombre}: sin calificar")
    else:
        estado = "Aprobado" if media >= 5 else "Suspenso"
        print(f"{alumno.nombre}: {estado}, {media:.2f}")
```

Salida:

```text
Ana: Aprobado, 6.83
Marta: sin calificar
```

No se ha guardado «Aprobado» como verdad independiente de las notas: se calcula con ellas. Así, si cambian las notas, no necesitas acordarte de actualizar también un estado redundante.

En esta práctica los datos los produce el propio programa. Si el JSON viene de otra fuente, debes comprobar que cada registro tiene nombre, que las notas son una lista de números válidos y qué rango admites. Cargar JSON correcto sintácticamente no garantiza que sus datos cumplan las reglas de tu clase.

### 21.2. Pipeline editorial

| Necesidad | Aplicación de esta unidad |
|---|---|
| Conservar una transcripción. | TXT con codificación explícita. |
| Intercambiar un borrador con título, texto, fuentes y estado. | JSON con una estructura definida. |
| Registrar muchos artículos y consultar pendientes. | SQLite en un prototipo local o una base de servidor en una aplicación compartida. |
| Exportar un listado para revisión manual. | CSV con cabeceras estables. |
| Adaptarse a un sistema que exige XML. | ElementTree y un esquema de etiquetas acordado. |

Un archivo JSON no verifica las afirmaciones de un artículo ni ejecuta un agente: conserva datos que otro componente podrá utilizar. Tampoco conviene guardar un texto completo como una sola celda CSV si la interfaz de trabajo necesita sus párrafos y metadatos estructurados; elige el formato según el recorrido real.

### 21.3. Análisis de datos y Power BI

Un CSV exportado puede servir como entrada para un análisis local. Lo que has aprendido a comprobar —cabeceras, separadores, codificación, tipos y claves— es parte del trabajo previo a modelar datos.

Unir tablas de fuentes diferentes exige acordar identificadores, unidades y reglas, igual que con los sueldos y las monedas del XML. El formato de archivo solo transporta la información; no resuelve la calidad ni las relaciones del modelo.

## 22. Elegir formato y mejorar una importación

**Ampliación práctica posterior al curso.** Esta sección resume criterios útiles; no presupone que una tecnología sea siempre mejor.

| Necesidad principal | Primera opción que valoraría | Motivo y límite |
|---|---|---|
| Texto largo sin estructura adicional. | TXT. | Sencillo; tendrás que definir cómo separar metadatos si los necesitas. |
| Tabla para intercambiar con hojas de cálculo. | CSV. | Portable; no conserva por sí solo un esquema rico de tipos o relaciones. |
| Configuración o documento con campos y listas anidadas. | JSON. | Cercano a diccionarios y listas; requiere validación del contenido esperado. |
| Integración que ya exige etiquetas y atributos. | XML. | Sigue la estructura del sistema receptor; suele ser más explícito y verboso. |
| Aplicación local con búsquedas y actualizaciones frecuentes. | SQLite. | Permite consultas y transacciones sin montar un servidor separado. |
| Servicio compartido con una base gestionada en servidor. | MySQL u otro motor adecuado al proyecto. | Requiere operación, acceso y diseño de servidor; el conector Python es solo una pieza. |

SQLite también admite escenarios con varias conexiones; no equivale a «solo puede usarlo una persona». La decisión depende del patrón de concurrencia, del despliegue y de los requisitos, no solo del tamaño de un archivo.

### 22.1. Un recorrido de importación que puedas explicar

Antes de diseñar una carga, responde:

1. ¿Qué columnas o campos son obligatorios?
2. ¿Qué tipos, unidades y valores se permiten?
3. ¿Qué identifica de forma estable a un registro?
4. ¿Qué harás si llega dos veces?
5. ¿Se rechaza toda la carga o se registran las filas fallidas y se continúa?
6. ¿Qué resultado debe guardarse y cómo comprobarás el número de registros?

No son pasos adicionales que un formato realice por ti. En clase ya has visto las consecuencias de no decidirlos: ceros de respaldo, identificadores repetidos y valores textuales que parecían números.

### 22.2. JSON Lines para un registro por línea

Si necesitas registrar eventos, un formato posible es JSON Lines: cada línea contiene un documento JSON completo. Por ejemplo:

```text
{"evento": "borrador_creado", "id": 1}
{"evento": "revision_completada", "id": 1}
```

Eso no es un único array JSON. Se lee línea a línea con `json.loads(linea)`; no con un único `json.load` esperando que interprete todos los documentos como uno. Al escribir, cada registro requiere su salto de línea.

### 22.3. Escritura y recursos

Para reemplazar un archivo importante, una ampliación habitual es escribir primero una versión temporal en el mismo sistema de archivos y sustituir el destino cuando la escritura termina bien. Eso reduce el riesgo de dejar el archivo anterior truncado si falla la generación; no sustituye a las copias ni garantiza por sí solo todos los aspectos de durabilidad.

Para un volumen grande, recorrer un TXT o CSV evita cargarlo completo. Un JSON que contiene una lista enorme se suele cargar entero con `json.load`; JSON Lines u otra estrategia pueden encajar mejor según el caso. En SQL, filtra en la consulta las filas que necesitas, en lugar de traer siempre toda la tabla para descartarlas después.

Si una aplicación permite modificar datos desde varios puntos, mantén una única definición de las reglas. Por ejemplo, que la importación CSV y el formulario de una app no interpreten de manera diferente el sueldo, una fecha o el identificador de un alumno.

## 23. Repaso, prácticas y correcciones

### 23.1. Chuleta de operaciones

| Quiero… | Operación |
|---|---|
| Abrir sin vaciar para leer. | `open(ruta, "r", encoding="utf-8")`. |
| Reescribir un archivo de texto. | Modo `w`. |
| Añadir al final. | Modo `a`. |
| Volver a leer desde el principio. | `seek(0)`. |
| Separar una cadena en líneas sin conservar sus saltos. | `texto.splitlines()`. |
| Leer filas CSV como listas. | `csv.reader`. |
| Leer filas CSV por nombre de columna. | `csv.DictReader`. |
| Escribir varias filas CSV. | `writerows`. |
| Acceder al nombre de una etiqueta XML. | `.tag`. |
| Consultar el texto de un elemento XML. | `.text`. |
| Consultar un atributo XML. | `.get(nombre)` o `.attrib[nombre]`. |
| Serializar a un texto JSON. | `json.dumps`. |
| Recuperar un dato desde texto JSON. | `json.loads`. |
| Guardar o leer un archivo JSON. | `json.dump` y `json.load`. |
| Convertir objetos propios no admitidos por defecto. | Mapeo explícito, `default` o un encoder. |
| Reconstruir algunos diccionarios como objetos propios. | `object_hook`. |
| Insertar varios registros SQL. | `executemany`. |
| Recoger una fila o todas las restantes. | `fetchone` o `fetchall`. |
| Confirmar o revertir cambios pendientes. | `commit` o `rollback`. |

### 23.2. Problemas del material y matices comprobados

| Fuente | Problema o matiz | Qué estudiar |
|---|---|---|
| Texto, `lectura.py` | Continúa después de una apertura fallida. | No usar un recurso que no se ha abierto. |
| Texto, `escritura.py` | Intenta cerrar desde `finally` aunque pueda no existir la variable. | Gestionar el recurso con `with` o condicionar el cierre. |
| Comentario de raw | Presenta `r` como función. | Es un prefijo de literal de cadena. |
| Lecturas sucesivas | `read()` consume el contenido restante. | Volver al principio o reabrir cuando corresponda. |
| CSV | Las cifras se reciben como texto con los lectores utilizados. | Convertir y validar antes de calcular. |
| XML | Texto, etiqueta y atributo se mezclan fácilmente. | Distinguir `.text`, `.tag` y `.attrib`. |
| XML, `method=""` | Funcionó como método predeterminado en la comprobación. | Preferir `method="xml"` por claridad, sin inventar un error. |
| `tipos_json.py` | Mezcla `true` y `false` JSON con código Python ejecutable. | Separar las dos sintaxis. |
| Números JSON | Incluye notaciones hexadecimales, octales y binarias. | Son literales de Python; JSON usa su propia gramática numérica. |
| Codificador propio | Imprime al no reconocer un tipo y retorna `None`. | Comunicar el tipo no admitido o delegar en el encoder base. |
| Decodificador propio | Mezcla la sobrescritura de `decode` con el papel de `object_hook`. | Separar texto JSON de diccionario ya interpretado. |
| SQLite | Se repiten claves en una segunda ejecución del CRUD. | Elegir una estrategia de repetición y transacciones. |
| SQLite | `fetchone()` puede ser `None`. | Comprobar antes de acceder con `[0]`. |
| MySQL, nombre del archivo | `crud.py` solo contiene consultas. | Describir el código disponible, no deducirlo de su nombre. |
| PyMySQL original | No cierra explícitamente la conexión. | Cerrar conexión y cursores según el recurso usado. |

### 23.3. Prácticas para consolidar

1. **Texto:** copia el archivo original a minúsculas en otra salida y explica por qué no necesitas `seek(0)` si cierras y reabres para leer. Resultado: el origen se conserva y la copia contiene el texto transformado.
2. **CSV:** calcula suma y media de los sueldos del archivo actual. Resultados: `230000` y `57500`. Comprueba qué haría tu código con un archivo sin registros.
3. **XML:** crea otra copia con un cuarto empleado y evita repetir un `id` existente. La comprobación de unicidad tiene que estar en tu programa.
4. **JSON:** guarda dos alumnos, uno sin notas, y recupéralos como instancias. Comprueba que el alumno sin notas sigue sin calificar.
5. **SQLite:** consulta los productos ordenados por precio antes del borrado y después. Distingue la lista inicial de cuatro productos de la lista final de dos.
6. **Transacciones:** intenta insertar un código repetido dentro de un grupo de cambios y comprueba qué filas permanecen tras `rollback`.
7. **MySQL:** explica qué infraestructura necesitas además del paquete Python y qué consulta hace cada archivo del ZIP, aunque no tengas un servidor preparado.

### 23.4. Preguntas de comprensión

- **¿Leer un CSV convierte el sueldo a float?** No, debes realizar la conversión en los ejemplos utilizados.
- **¿`json.dumps` crea un archivo?** No, devuelve texto.
- **¿Un texto JSON válido garantiza que existe la clave `nombre`?** No, eso depende de su estructura y de tus reglas.
- **¿Guardar un diccionario JSON reconstruye automáticamente su clase al cargar?** No; debes programar esa reconstrucción si la necesitas.
- **¿XML y JSON son bases de datos relacionales?** No, son formatos de representación de datos.
- **¿`CREATE TABLE IF NOT EXISTS` evita códigos de producto repetidos?** No, es una condición de creación de tabla.
- **¿`commit` es lo mismo que cerrar?** No; confirma cambios pendientes, mientras que cerrar libera la conexión.
- **¿Un conector de MySQL crea por sí solo un servidor?** No.
- **¿El modo `w+` conserva el contenido anterior?** No; al abrirlo lo vacía.
- **¿Un segundo `read` después del final vuelve al principio?** No; necesitas mover la posición o volver a abrir.

## 24. Fuentes y mapa del material revisado

### 24.1. PDF y archivos Python

| Fuente | Contenido integrado | Apartados |
|---|---|---|
| PDF general, pp. 80–83 | Apertura, modos, lectura, escritura, añadido y borrado. | 2–7. |
| `Ejemplo15_Ficheros_Texto/lectura.py` | `read`, `splitlines`, `seek`, `readlines`, conversión a lista. | 3–4 y 7. |
| `Ejemplo15_Ficheros_Texto/escritura.py` | Rutas, raw, apertura, escritura y cierre. | 2–3, 5 y 7. |
| `Ejemplo15_Ficheros_Texto/ejercicio_lectura_escritura.py` | Copia en mayúsculas con `w+t`. | 6. |
| `Ejemplo16_CSV/lectura.py` | `reader`, `DictReader` y acceso a campos. | 8–9. |
| `Ejemplo16_CSV/escritura.py` | `writer`, `DictWriter`, cabeceras y productos. | 10. |
| `Ejemplo17_XML/leer_xml.py` | Parseo, raíz, búsqueda y propiedades de elementos. | 11. |
| `Ejemplo17_XML/escribir_xml.py` | Creación de nodos, atributos y escritura. | 12. |
| `Ejemplo18_JSON/tipos_json.py` | Sintaxis y tipos, con correcciones. | 13. |
| `Ejemplo18_JSON/metodos_json.py` | Conversión de tipos, callbacks y persona. | 14–15. |
| `Ejemplo18_JSON/encoder_decoder.py` | Encoder y decoder especializados. | 15. |
| `Ejemplo19_sqlite3/crear_estructura.py` | Conexión y creación de `PRODUCTOS`. | 16. |
| `Ejemplo19_sqlite3/crud.py` | Inserción, consultas, actualización y borrado. | 17–18. |
| `Ejemplo20_mysql/prueba.py` | PyMySQL y consulta del catálogo del servidor. | 19. |
| `Ejemplo20_mysql/crud.py` | Connector/Python y consultas de tablas y productos. | 19. |

### 24.2. Datos y ejercicios personales

| Archivo revisado | Qué aporta |
|---|---|
| `fichero.txt`, `fichero2.txt` | Origen de texto y copia en mayúsculas. |
| `empleados.csv` | Cuatro empleados, cabeceras y sueldos de referencia. |
| `productos.csv`, `productos2.csv` | Dos escrituras equivalentes de cinco productos. |
| `empleados.xml`, `empleados_2.xml` | Árbol original de dos empleados y ampliado de tres. |
| `tienda.db` | Estado final de dos productos tras el CRUD, consultado sin modificar. |
| [examen5.py](../modulo5/examen5.py) | Ejercicio personal de clase `Vehiculo`; se mantiene en POO. |
| [wxamenfinal.py](../modulo5/wxamenfinal.py) | Alumnos, notas, promedio y excepciones; puente hacia persistencia en el apartado 21. |

### 24.3. Documentación oficial de apoyo

- [Python: lectura y escritura de archivos](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files).
- [Python: pathlib](https://docs.python.org/3/library/pathlib.html).
- [Python: csv](https://docs.python.org/3/library/csv.html).
- [Python: ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html).
- [Python: json](https://docs.python.org/3/library/json.html).
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html).
- [MySQL Connector/Python: conexión](https://dev.mysql.com/doc/connector-python/en/connector-python-example-connecting.html).
- [PyMySQL: ejemplos de conexión y consultas](https://pymysql.readthedocs.io/en/latest/user/examples.html).

Las propuestas de `Path`, lectura progresiva, gestión de errores más específica, JSON en archivos, reconstrucción con marcas de tipo, transacciones, importación completa y persistencia de alumnos son ampliaciones didácticas. Los ejemplos se han adaptado para estudiar y ejecutar sobre copias; los originales permanecen conservados.

**Verificación de esta versión:** se han ejecutado los 23 bloques Python locales sobre copias de los datos o bases en memoria. Se han contrastado los resultados de texto, CSV, XML, JSON, SQLite y alumnos, y se han probado importaciones con cabeceras incompletas, números inválidos, valores no finitos, nombres vacíos y claves repetidas. Los dos bloques de MySQL se han comprobado sintácticamente; requieren un servidor para validar su ejecución. Se ha confirmado que todos los archivos originales conservan su contenido.
