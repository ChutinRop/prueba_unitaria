# Ejemplo de Pruebas Unitarias en Python

Este proyecto contiene un ejemplo sencillo de cómo implementar y ejecutar pruebas unitarias en Python utilizando la librería estándar `unittest`.

## Estructura del Proyecto

*   `calculator.py`: Contiene la clase `Calculator` con operaciones básicas (suma, resta, multiplicación y división).
*   `test_calculator.py`: Contiene las pruebas unitarias que validan el correcto funcionamiento de la calculadora.

## Requisitos

*   Python 3.x instalado.

## Cómo Funciona

La clase `Calculator` realiza operaciones matemáticas simples. Incluye validación para evitar la división por cero, lanzando una excepción `ValueError`.

Las pruebas unitarias en `test_calculator.py` verifican:
1.  **Suma:** `2 + 3 = 5`
2.  **Resta:** `10 - 5 = 5`
3.  **Multiplicación:** `3 * 4 = 12`
4.  **División:** `10 / 2 = 5` y el manejo de error al dividir por `0`.

## Cómo Ejecutar las Pruebas

Puedes ejecutar las pruebas de dos maneras desde tu terminal:

### Opción 1: Ejecutar el archivo directamente
```bash
python test_calculator.py
```

### Opción 2: Usar el descubridor de pruebas de Python
```bash
python -m unittest discover
```

## Ejemplo de Salida Exitosa

Al ejecutar las pruebas, deberías ver algo como esto:
```text
....
----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
```
Donde cada punto `.` representa una prueba que pasó correctamente.
