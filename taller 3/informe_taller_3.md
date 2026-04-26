# Informe Taller 3 - Procesos, Subprocesos e Hilos

**Asignatura:** Sistemas Operativos

**Estudiante:** Maria del Mar

**Fecha:** 18 de abril de 2026

**Objetivo del taller:** Analizar y comprender el funcionamiento de los procesos, subprocesos e hilos en un sistema operativo, mediante ejemplos reales, representacion grafica y experimentacion con herramientas del sistema.

## Parte 1. Analisis de un programa: Excel

### 1. Proceso principal asociado a Excel
El proceso principal de Excel es la instancia de la aplicacion encargada de cargar la interfaz grafica, administrar la memoria del libro abierto, coordinar los calculos, atender eventos del usuario y comunicarse con el sistema operativo para acceder a archivos, impresoras y recursos de red.

En Windows, este proceso suele verse como EXCEL.EXE dentro del administrador de tareas o en herramientas como Process Explorer.

### 2. Ejemplo de subproceso que puede generarse durante el uso de Excel
Un ejemplo de subproceso o proceso relacionado puede aparecer cuando Excel invoca un componente externo para:

- Exportar un archivo a PDF.
- Ejecutar una macro que interactua con otra aplicacion de Office.
- Abrir una vista previa de impresion que depende de servicios externos del sistema.

Para este taller, se propone como ejemplo la generacion de un archivo PDF desde Excel. En este escenario, Excel sigue siendo el proceso principal y puede apoyarse en un proceso o componente adicional del sistema para completar la exportacion.

### 3. Tres hilos dentro del proceso principal
Dentro del proceso principal de Excel pueden ejecutarse varios hilos al mismo tiempo. Por ejemplo:

1. Hilo de interfaz grafica.
   Atiende clics, escritura en celdas, desplazamiento de hojas y actualizacion visual de la ventana.

2. Hilo de calculo.
   Ejecuta formulas, recalculos automaticos, funciones matematicas y actualizacion de resultados.

3. Hilo de guardado o acceso a archivos.
   Gestiona operaciones de apertura, guardado automatico, recuperacion y escritura del libro en disco.

### 4. Relacion entre proceso, subproceso y hilos
La relacion jerarquica puede entenderse asi:

- El proceso principal es Excel, es decir, la aplicacion en ejecucion con su espacio de memoria, identificador de proceso y recursos propios.
- Dentro de ese proceso existen varios hilos, que permiten ejecutar tareas diferentes de manera concurrente sin abrir otra aplicacion independiente.
- El subproceso o proceso relacionado aparece cuando Excel delega una tarea complementaria a otro componente o aplicacion del sistema.

En otras palabras, el proceso principal contiene hilos y puede ademas originar o relacionarse con otros procesos para ampliar su funcionalidad.

## Parte 2. Representacion grafica

El siguiente diagrama muestra una posible estructura de Excel, sus hilos y un proceso relacionado durante la exportacion a PDF.

```mermaid
flowchart TD
    A[Proceso principal: Excel EXCEL.EXE]
    B[Hilo 1: Interfaz grafica]
    C[Hilo 2: Calculo de formulas]
    D[Hilo 3: Guardado / acceso a archivos]
    E[Proceso relacionado: Exportacion a PDF]
    F[Hilo del proceso PDF: Renderizado]
    G[Hilo del proceso PDF: Escritura del archivo]

    A --> B
    A --> C
    A --> D
    A --> E
    E --> F
    E --> G
```

### Explicacion del diagrama
- Excel aparece como proceso principal porque es la aplicacion base que controla la ejecucion.
- Los hilos internos permiten dividir tareas para que la aplicacion responda al usuario mientras calcula o guarda informacion.
- El proceso relacionado de exportacion a PDF representa una tarea complementaria que puede ejecutarse con apoyo del sistema.

## Parte 3. Exploracion en el sistema operativo

### Herramienta utilizada
Se instalo Process Explorer de Sysinternals para cumplir el requerimiento del taller.

### Programa seleccionado
Se selecciono Visual Studio Code como programa en ejecucion, porque estaba activo en el sistema al momento del analisis.

### Proceso principal observado
- Nombre del proceso principal: Code.exe
- PID principal observado: 23524
- Ruta del ejecutable: C:\Users\juana\AppData\Local\Programs\Microsoft VS Code\Code.exe

### Procesos relacionados o hijos observados
Se identificaron multiples procesos hijos asociados al proceso principal de VS Code. Algunos de los observados fueron:

- PID 4012
- PID 6940
- PID 9956
- PID 17440
- PID 20776
- PID 23060
- PID 25508
- PID 28872
- PID 30320

Esto evidencia que VS Code trabaja con arquitectura multiproceso. En este modelo, el proceso principal coordina la aplicacion y otros procesos se encargan de tareas especificas, como renderizado de ventanas, extensiones, terminales integradas o servicios de fondo.

### Cantidad de hilos asociados
Durante la observacion se encontraron varios procesos Code.exe con diferentes cantidades de hilos. Por ejemplo:

- Proceso principal PID 23524: 58 hilos
- Proceso hijo PID 4012: 18 hilos
- Proceso hijo PID 6940: 29 hilos
- Proceso hijo PID 20776: 30 hilos

### Analisis de lo observado
La informacion observada permite concluir lo siguiente:

1. Un programa moderno no siempre funciona como un unico proceso simple.
2. VS Code usa varios procesos para aislar responsabilidades y mejorar estabilidad.
3. Cada proceso puede contener multiples hilos para ejecutar trabajo concurrente.
4. Esta organizacion mejora el rendimiento, porque permite atender diferentes tareas al mismo tiempo sin bloquear completamente la interfaz.

### Captura de pantalla
La captura debe realizarse en Process Explorer mostrando el proceso Code.exe y la informacion de detalle correspondiente.

Texto sugerido para acompañar la imagen:

> En Process Explorer se observa que Visual Studio Code no trabaja como un unico flujo de ejecucion, sino como un conjunto de procesos relacionados. El proceso principal coordina la aplicacion y varios procesos hijos ejecutan tareas especificas. Ademas, cada uno posee multiples hilos, lo cual evidencia concurrencia y distribucion interna del trabajo.

## Parte 4. Implementacion en Python con hilos

### Descripcion general
Se desarrollo un programa en Python usando el modulo threading. El algoritmo crea tres hilos que ejecutan tareas concurrentes:

- Un hilo simula lectura de datos.
- Un hilo simula procesamiento de datos.
- Un hilo simula guardado de resultados.

### Explicacion del funcionamiento

#### Como se crean los hilos
Cada hilo se crea mediante threading.Thread, indicando:

- El nombre del hilo.
- La funcion objetivo que debe ejecutar.
- Los parametros que necesita.

#### Que tarea ejecuta cada hilo
- Lector: simula la lectura de bloques de informacion.
- Procesador: simula operaciones de calculo sobre los datos.
- Guardador: simula el registro o persistencia de resultados.

#### Que sucede durante la ejecucion concurrente
Cuando el programa inicia los hilos, las tareas avanzan de manera intercalada. Esto significa que el procesador no espera a que el lector termine completamente para empezar, ni el guardador depende de que los otros finalicen toda su labor antes de ejecutarse. El sistema operativo asigna tiempo de CPU a cada hilo y permite observar concurrencia en la salida por pantalla.

### Codigo fuente
El codigo correspondiente se encuentra en el archivo hilos_taller.py.

### Instrucciones de ejecucion
Para ejecutar el programa en Windows desde PowerShell, ubicate en la carpeta del taller y ejecuta el archivo Python con el siguiente comando:

```powershell
cd "C:\Users\juana\OneDrive\Escritorio\maria del mar taller 3\taller 3"
C:/Users/juana/AppData/Local/Microsoft/WindowsApps/python3.13.exe .\hilos_taller.py
```

Al ejecutarlo, se observara en pantalla la salida intercalada de los tres hilos, lo que demuestra concurrencia durante el procesamiento.

## Conclusiones

El taller permite diferenciar claramente tres conceptos fundamentales de sistemas operativos:

- Proceso: programa en ejecucion con recursos propios.
- Hilo: unidad de ejecucion dentro de un proceso.
- Multiproceso: colaboracion entre varios procesos relacionados.

Tambien se evidencia que las aplicaciones modernas combinan procesos e hilos para mejorar rendimiento, modularidad y capacidad de respuesta.