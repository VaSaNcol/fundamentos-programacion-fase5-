"""
Fase 5 - Evaluación Final POA | Problema 1: Evaluación de compromiso en sesiones de clientes.

Formato de cada fila de la matriz:
    [ID del Cliente, Duración de la sesión (en segundos), Número de clics]

Reglas de negocio:
    - "Alto"  si Duración > 180 segundos y Clics > 8
    - "Bajo"  si Duración < 60 segundos o Clics < 3
    - "Medio" en cualquier otro caso
"""


def clasificar_compromiso(duracion_segundos: int, numero_clics: int) -> str:
    """Calcula la clasificación de compromiso de una sesión."""
    if duracion_segundos < 0 or numero_clics < 0:
        raise ValueError("La duración y el número de clics deben ser valores no negativos.")

    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    if duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    return "Medio"


def generar_informe_sesiones(matriz_sesiones: list[list]) -> list[tuple[str, str]]:
    """Recorre la matriz de sesiones con un ciclo for y retorna (id_cliente, clasificacion)."""
    resultados = []
    for fila in matriz_sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        resultados.append((id_cliente, nivel))
    return resultados


def mostrar_informe(matriz_sesiones: list[list]) -> None:
    """Imprime el informe detallado de compromiso por cliente y un resumen de totales."""
    resultados = generar_informe_sesiones(matriz_sesiones)
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    print("\n" + "=" * 58)
    print("INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 58)
    print(f"{'ID Cliente':<15} {'Duración (s)':<15} {'Clics':<10} {'Compromiso':<12}")
    print("-" * 58)

    for indice, fila in enumerate(matriz_sesiones):
        id_cliente, duracion, clics = fila[0], fila[1], fila[2]
        _, clasificacion = resultados[indice]
        conteo[clasificacion] += 1
        print(f"{id_cliente:<15} {duracion:<15} {clics:<10} {clasificacion:<12}")

    print("-" * 58)
    print(
        f"Total sesiones: {len(matriz_sesiones)} | "
        f"Alto: {conteo['Alto']} | Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}"
    )


def leer_id_cliente(mensaje: str) -> str:
    """Solicita y valida que el ID del cliente no esté vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: el ID del cliente no puede estar vacío.")


def leer_entero_no_negativo(mensaje: str) -> int:
    """Solicita y valida un número entero mayor o igual a cero."""
    while True:
        entrada = input(mensaje).strip()
        try:
            numero = int(entrada)
            if numero >= 0:
                return numero
            print("Error: ingrese un número entero mayor o igual a 0.")
        except ValueError:
            print("Error: entrada inválida. Ingrese únicamente números enteros.")


def agregar_sesion(matriz_sesiones: list[list]) -> None:
    """Permite registrar una nueva sesión en la matriz con validación de datos."""
    print("\n--- Registrar nueva sesión ---")
    id_cliente = leer_id_cliente("ID del cliente (ej. CLI-107): ")
    duracion = leer_entero_no_negativo("Duración de la sesión en segundos: ")
    clics = leer_entero_no_negativo("Número de clics realizados: ")

    matriz_sesiones.append([id_cliente, duracion, clics])
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"Sesión '{id_cliente}' agregada correctamente. Clasificación: {clasificacion}.")


def ejecutar_menu(matriz_sesiones: list[list]) -> None:
    """Ejecuta el menú interactivo principal utilizando una estructura repetitiva while."""
    while True:
        print("\n" + "-" * 44)
        print("MENÚ - EVALUACIÓN DE COMPROMISO DE CLIENTES")
        print("-" * 44)
        print("1. Ver informe de sesiones registradas")
        print("2. Agregar una nueva sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == "1":
            mostrar_informe(matriz_sesiones)
        elif opcion == "2":
            agregar_sesion(matriz_sesiones)
        elif opcion == "3":
            print("Programa finalizado. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor seleccione 1, 2 o 3.")


def main() -> None:
    """Inicializa la matriz con al menos 5 sesiones e inicia el menú del sistema."""
    sesiones = [
        ["CLI-101", 240, 12],  # Alto: > 180 s y > 8 clics
        ["CLI-102", 45, 5],    # Bajo: < 60 s
        ["CLI-103", 150, 6],   # Medio: valores intermedios
        ["CLI-104", 300, 2],   # Bajo: < 3 clics aunque duración sea alta
        ["CLI-105", 180, 9],   # Medio: duración igual a 180 (no supera 180)
        ["CLI-106", 210, 15],  # Alto: > 180 s y > 8 clics
    ]
    ejecutar_menu(sesiones)


if __name__ == "__main__":
    main()
