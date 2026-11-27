# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Juan Diego Bedoya Arrieta
# Grupo: 213022_102
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes.


def clasificar_compromiso(duracion: int, clics: int) -> str:
    # Evalúa la duración en segundos y la cantidad de clics de una sesión.
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones: list) -> None:
    # Recorre la matriz de sesiones, clasifica cada fila e imprime el reporte.
    total_alto = 0
    total_medio = 0
    total_bajo = 0

    print("\n" + "=" * 46)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 46)
    print(f"{'ID del Cliente':<20} | {'Clasificación':<20}")
    print("-" * 46)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        if nivel == "Alto":
            total_alto += 1
        elif nivel == "Medio":
            total_medio += 1
        else:
            total_bajo += 1

        print(f"{id_cliente:<20} | {nivel:<20}")

    print("-" * 46)
    print(f"Total sesiones evaluadas: {len(matriz_sesiones)}")
    print(f"Resumen -> Alto: {total_alto} | Medio: {total_medio} | Bajo: {total_bajo}")
    print("=" * 46)


def leer_entero_no_negativo(mensaje: str) -> int:
    # Valida que el dato ingresado sea un número entero mayor o igual a cero.
    while True:
        entrada = input(mensaje).strip()
        if entrada.isdigit():
            return int(entrada)
        print("Error: ingrese un número entero válido (0 o mayor).")


def registrar_nueva_sesion(matriz_sesiones: list) -> None:
    # Solicita los datos de una nueva sesión y la agrega a la matriz.
    id_cliente = input("Ingrese el ID del cliente (ej. CLI-107): ").strip()
    while not id_cliente:
        id_cliente = input("El ID no puede estar vacío. Ingrese el ID del cliente: ").strip()

    duracion = leer_entero_no_negativo("Ingrese la duración de la sesión (en segundos): ")
    clics = leer_entero_no_negativo("Ingrese el número de clics: ")

    matriz_sesiones.append([id_cliente, duracion, clics])
    print(f"Sesión de '{id_cliente}' registrada correctamente.")


def main() -> None:
    # Matriz inicial: [ID del Cliente, Duración de la sesión (s), Número de clics]
    sesiones = [
        ["CLI-101", 240, 12],
        ["CLI-102", 45, 7],
        ["CLI-103", 150, 2],
        ["CLI-104", 180, 8],
        ["CLI-105", 120, 5],
        ["CLI-106", 310, 15],
    ]

    while True:
        print("\n--- MENÚ DE EVALUACIÓN DE SESIONES ---")
        print("1. Generar informe de compromiso (matriz actual)")
        print("2. Registrar una nueva sesión en la matriz")
        print("3. Salir")

        opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == "1":
            generar_informe_sesiones(sesiones)
        elif opcion == "2":
            registrar_nueva_sesion(sesiones)
        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()