# Taller 3 - Procesos, Subprocesos e Hilos

**Asignatura:** Sistemas Operativos  
**Estudiante:** Maria del Mar  
**Fecha:** 18 de abril de 2026  

## Objetivo

Analizar y comprender el funcionamiento de los procesos, subprocesos e hilos en un sistema operativo, mediante ejemplos reales, representacion grafica y experimentacion con herramientas del sistema.

## Parte 1. Analisis de un programa: Excel

### Proceso principal asociado a Excel

El proceso principal de Excel es la instancia de la aplicacion que se ejecuta en memoria y que administra los recursos necesarios para que el programa funcione correctamente. Este proceso se encarga de cargar la interfaz grafica, abrir y guardar archivos, realizar calculos, responder a las acciones del usuario y comunicarse con el sistema operativo.

En un sistema Windows, este proceso normalmente aparece como EXCEL.EXE.

### Ejemplo de subproceso o proceso relacionado

Durante el uso de Excel puede generarse un proceso relacionado cuando el programa delega una tarea complementaria. Un ejemplo claro es la exportacion de un archivo a PDF. En este caso, Excel sigue siendo el proceso principal, pero puede apoyarse en componentes adicionales del sistema para completar la tarea.

### Tres hilos dentro del proceso principal

Dentro del proceso principal de Excel pueden ejecutarse varios hilos de manera concurrente. Tres ejemplos son los siguientes:

1. Hilo de interfaz grafica.  
   Atiende clics, desplazamientos, seleccion de celdas y actualizacion visual de la hoja de calculo.

2. Hilo de calculo.  
   Procesa formulas, funciones y recalculos automaticos del libro.

3. Hilo de guardado o acceso a archivos.  
   Gestiona la apertura de documentos, el autoguardado y la escritura de datos en el disco.

### Relacion entre proceso, subproceso y hilos

La relacion entre estos elementos puede explicarse asi:

- El proceso principal corresponde a Excel como programa en ejecucion.
- Dentro del proceso principal existen varios hilos que permiten realizar diferentes tareas al mismo tiempo.
- Adicionalmente, pueden generarse procesos relacionados cuando Excel necesita apoyo externo para funciones especificas, como exportar un documento o comunicarse con otros componentes del sistema.

## Parte 2. Representacion grafica

El diagrama propuesto representa la estructura de Excel como proceso principal, sus hilos internos y un proceso relacionado durante la exportacion a PDF.

**Figura 1.** Diagrama del proceso principal, los hilos asociados y el proceso relacionado de exportacion a PDF.

### Explicacion del diagrama

En el diagrama, Excel aparece como proceso principal porque es la aplicacion base. De este dependen varios hilos que permiten la ejecucion concurrente de tareas como la interfaz, el calculo y el guardado. Tambien se muestra un proceso relacionado para la exportacion a PDF, el cual puede tener sus propios hilos de trabajo.

## Parte 3. Exploracion en el sistema operativo

### Herramienta utilizada

Se utilizo Process Explorer de Sysinternals para analizar un programa en ejecucion dentro del sistema operativo.

### Programa seleccionado

El programa seleccionado fue Visual Studio Code, ya que se encontraba en ejecucion durante el desarrollo del taller.

### Proceso principal observado

- Nombre del proceso principal: Code.exe
- PID principal observado: 23524
- Ruta del ejecutable: instalacion local de Visual Studio Code en Windows

### Procesos relacionados o hijos observados

Se identificaron varios procesos hijos asociados al proceso principal de VS Code. Entre ellos se encontraron los siguientes PID:

- 4012
- 6940
- 9956
- 17440
- 20776
- 23060
- 25508
- 28872
- 30320

Esto demuestra que VS Code utiliza una arquitectura multiproceso, donde diferentes procesos se encargan de funciones especificas como renderizado, extensiones, servicios internos y componentes de fondo.

### Cantidad de hilos observados

Durante el analisis se observaron diferentes cantidades de hilos en varias instancias del proceso Code.exe. Por ejemplo:

- PID 23524: 58 hilos
- PID 4012: 18 hilos
- PID 6940: 29 hilos
- PID 20776: 30 hilos

### Analisis de lo observado

La observacion realizada permite concluir que los programas modernos no trabajan como una sola unidad simple. En cambio, dividen sus tareas entre varios procesos y, dentro de cada uno, utilizan multiples hilos para ejecutar operaciones concurrentes. Esta organizacion mejora la eficiencia, la estabilidad y la capacidad de respuesta del programa.

**Figura 2.** Captura de Process Explorer con el proceso Code.exe seleccionado y sus detalles de ejecucion.

### Explicacion de la imagen

En la captura de Process Explorer se observa que Visual Studio Code se ejecuta mediante varios procesos relacionados. El proceso principal coordina la aplicacion y otros procesos hijos desarrollan tareas especificas. Ademas, la cantidad de hilos evidencia que dentro de cada proceso tambien existe concurrencia.

## Parte 4. Implementacion en Python con hilos

### Descripcion del algoritmo

Se desarrollo un programa en Python utilizando el modulo threading. El algoritmo crea tres hilos que simulan actividades distintas: lectura, procesamiento y guardado. Los hilos se ejecutan de manera concurrente y muestran su progreso en pantalla.

### Explicacion del funcionamiento

Los hilos se crean mediante la clase threading.Thread. Cada uno recibe como parametros la funcion que va a ejecutar, un nombre y los datos necesarios para su tarea. Luego, desde la funcion principal, todos los hilos son iniciados con start() y el programa espera su finalizacion con join().

Durante la ejecucion, la salida en consola aparece intercalada, lo que demuestra que el sistema operativo distribuye el tiempo de procesador entre los distintos hilos y permite la concurrencia.

### Codigo fuente comentado

```python
"""Ejemplo de uso de hilos en Python para el Taller 3 de Sistemas Operativos.

Este programa crea varios hilos para simular tareas concurrentes.
Cada hilo imprime en pantalla el avance de una actividad distinta.
"""

# Se importa threading para crear y administrar hilos.
import threading

# Se importa time para pausar la ejecucion y hacer visible la concurrencia.
import time

# Se importa datetime para mostrar la hora exacta de cada mensaje en pantalla.
from datetime import datetime


def tarea(nombre: str, accion: str, repeticiones: int, pausa: float) -> None:
    """Ejecuta una tarea repetitiva dentro de un hilo.

    Args:
        nombre: Nombre del hilo o tarea que se mostrara en pantalla.
        accion: Descripcion breve de la accion que realiza el hilo.
        repeticiones: Numero de veces que la accion se repetira.
        pausa: Tiempo de espera entre cada repeticion.
    """

    # Se recorre la cantidad de repeticiones definidas para la tarea.
    for paso in range(1, repeticiones + 1):
        # Se captura la hora actual para registrar cuando trabaja cada hilo.
        marca = datetime.now().strftime("%H:%M:%S")

        # Se muestra el avance del hilo con su nombre, accion y numero de paso.
        print(f"[{marca}] {nombre}: {accion} {paso}/{repeticiones}")

        # Se pausa el hilo para simular trabajo y permitir la intercalacion con otros hilos.
        time.sleep(pausa)


def main() -> None:
    """Funcion principal del programa.

    Crea tres hilos, los inicia y espera a que todos terminen.
    """

    # Se construye una lista con tres hilos diferentes.
    # Cada hilo ejecuta la misma funcion, pero con datos distintos.
    hilos = [
        threading.Thread(
            # La funcion objetivo que ejecutara este hilo es tarea.
            target=tarea,
            # El nombre del hilo ayuda a identificarlo durante la ejecucion.
            name="Lector",
            # Los argumentos indican que este hilo simula lectura de datos.
            args=("Lector", "leyendo bloque", 5, 0.7),
        ),
        threading.Thread(
            # Este segundo hilo representa el procesamiento de informacion.
            target=tarea,
            name="Procesador",
            args=("Procesador", "procesando bloque", 5, 0.9),
        ),
        threading.Thread(
            # Este tercer hilo representa el guardado de resultados.
            target=tarea,
            name="Guardador",
            args=("Guardador", "guardando resultado", 5, 1.1),
        ),
    ]

    # Este mensaje indica que el flujo principal del programa ha comenzado.
    print("Inicio del programa principal")

    # Se inicia cada hilo para que sus tareas comiencen a ejecutarse.
    for hilo in hilos:
        hilo.start()

    # Se espera a que todos los hilos terminen antes de cerrar el programa.
    for hilo in hilos:
        hilo.join()

    # Este mensaje final aparece cuando ya no queda ningun hilo en ejecucion.
    print("Todos los hilos finalizaron")


if __name__ == "__main__":
    # Esta condicion verifica que el archivo se esta ejecutando directamente.
    # Si se cumple, se llama a la funcion principal del programa.
    main()
```

### Evidencia de ejecucion

**Figura 3.** Evidencia de la ejecucion del programa en PowerShell mostrando la concurrencia entre hilos.

### Instrucciones para ejecutar el programa

En PowerShell, se debe ingresar a la carpeta del taller y ejecutar el archivo con el siguiente comando:

```powershell
cd taller 3
python .\hilos_taller.py
```

Si el comando python no funciona en el equipo, tambien puede usarse py:

```powershell
cd taller 3
py .\hilos_taller.py
```

## Conclusiones

Este taller permite comprender que un proceso es un programa en ejecucion con recursos propios, mientras que un hilo es una unidad de ejecucion dentro de ese proceso. Tambien muestra que los sistemas modernos combinan procesos e hilos para mejorar el rendimiento y dividir tareas de forma eficiente.

La practica con Process Explorer y con Python permite observar estos conceptos no solo desde la teoria, sino tambien desde la experimentacion directa dentro del sistema operativo.