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