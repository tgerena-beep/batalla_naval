# Batalla Naval

Proyecto final del curso de Programación de Computadores (1er semestre).
Autor: Tomás Gustavo Gerena Calle

## Descripción

Juego de Batalla Naval en consola, hecho en Python, para **dos jugadores en el mismo computador**.
Cada jugador tiene un tablero de 8 × 8 y una flota de cinco barcos:

| Barco        | Tamaño |
|--------------|--------|
| Portaaviones | 5      |
| Acorazado    | 4      |
| Crucero      | 3      |
| Submarino    | 3      |
| Destructor   | 2      |

## Cómo ejecutarlo

1. Instalar Python 3.
2. Descargar `batalla_naval.py`.
3. En la terminal, dentro de la carpeta del proyecto:

```
python batalla_naval.py
```

(En Windows, si `python` no funciona, usar `py batalla_naval.py`.)

## Cómo se juega

1. En el menú principal elige **1. Jugar** e ingresa el nombre de cada jugador.
2. Cada jugador ubica sus barcos de forma **manual** (coordenada inicial y orientación H/V) o **aleatoria**.
3. Los jugadores se turnan para disparar escribiendo una coordenada, por ejemplo `B3`.
4. `X` indica impacto y `o` indica agua. El programa avisa cuando un barco se hunde.
5. Gana quien hunda primero todos los barcos del rival.

## Funcionalidades

- Menú principal: jugar, estadísticas, instrucciones y salir.
- Ubicación de barcos manual o aleatoria, con validación (dentro del tablero y sin superponerse).
- Disparos por turnos con validación de coordenadas y disparos repetidos.
- Detección de barcos hundidos mediante una **función recursiva** (`partes_sin_impactar`).
- Estadísticas (partidas jugadas y victorias por jugador) guardadas y leídas desde el archivo `estadisticas.txt`.

## Conceptos de programación usados

- Matrices (listas de listas) para los tableros.
- Listas y diccionarios para los barcos y los jugadores.
- Funciones, ciclos y condicionales.
- Recursión.
- Lectura y escritura de archivos de texto.
