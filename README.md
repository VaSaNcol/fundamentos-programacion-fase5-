# Fase 5 – Evaluación Final POA | Problema 1: Compromiso de Sesiones de Clientes

Solución desarrollada en **Python** bajo el paradigma de programación estructurada para el curso **Fundamentos de Programación (213022)** de la Universidad Nacional Abierta y a Distancia (**UNAD**).

## Datos académicos
- **Estudiante:** Andres Giovanny Vasquez Moreno
- **Grupo:** 213022_959
- **Programa Académico:** Ingeniería en Inteligencia Artificial y Ciencia de Datos
- **Centro:** CEAD José Acevedo y Gómez
- **Tutor:** Diomar Antonio Pineda Cervantes

---

## Descripción del problema
Una matriz almacena datos de sesiones de clientes en una plataforma digital con el formato por fila:

```text
[ID del Cliente, Duración de la sesión (en segundos), Número de clics]
```

### Reglas de clasificación
- **Alto:** si `Duración > 180` segundos **y** `Clics > 8`.
- **Bajo:** si `Duración < 60` segundos **o** `Clics < 3`.
- **Medio:** en cualquier otro caso.

---

## Tabla de requerimientos

| ID | Requerimiento | Entrada | Proceso / Regla | Salida |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Almacenar sesiones iniciales en matriz (≥ 5 filas) | `[id_cliente, duracion_s, clics]` | Lista de listas con 6 sesiones iniciales | Matriz en memoria |
| R2 | Clasificar compromiso (`clasificar_compromiso`) | `duracion_segundos`, `numero_clics` | Evaluación condicional `if` según las reglas de negocio | `"Alto"`, `"Medio"` o `"Bajo"` |
| R3 | Generar y mostrar informe (`generar_informe_sesiones`, `mostrar_informe`) | Matriz de sesiones | Recorrido con ciclo `for` y conteo por nivel | Tabla con ID del cliente, datos y clasificación |
| R4 | Gestión interactiva y validación (`ejecutar_menu`, `agregar_sesion`) | Opción de menú y datos por teclado | Ciclo `while` para menú y validación de enteros no negativos | Actualización de matriz e informe |

---

## Estructuras aplicadas
- **Secuenciales y de control (`if / elif / else`):** clasificación de compromiso, despacho de opciones del menú y validación de errores con `try / except`.
- **Repetición (`for` y `while`):** recorrido de la matriz de sesiones con `for`; ejecución continua del menú y validación de entradas con `while`.
- **Funciones modulares:** separación de responsabilidades (`clasificar_compromiso`, `generar_informe_sesiones`, `mostrar_informe`, `leer_id_cliente`, `leer_entero_no_negativo`, `agregar_sesion`, `ejecutar_menu`, `main`).

---

## Cómo ejecutar

### Ejecutar el programa principal
```bash
python3 problema_1_sesiones.py
```
