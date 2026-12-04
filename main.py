"""Mesa de Partes Digital-Sismo - programa principal (menú)."""
import sys

import expedientes
import reportes

try:
    sys.stdout.reconfigure(encoding="utf-8")  # tildes correctas en la terminal
except AttributeError:
    pass


def mostrar_menu():
    print("\n==============================")
    print("   MESA DE PARTES - SISMO")
    print("==============================")
    print("1. Registrar nueva solicitud")
    print("2. Buscar expediente")
    print("3. Análisis porcentual por distrito")
    print("4. Salir")


def menu():
    expedientes.cargar_expedientes()
    opcion = 0
    while opcion != 4:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            opcion = 0
        if opcion == 1:
            expedientes.registrar_solicitud()
        elif opcion == 2:
            expedientes.buscar_expediente()
        elif opcion == 3:
            reportes.generar_reporte()
        elif opcion == 4:
            print("Saliendo del sistema. Registros conservados en archivo.")
        else:
            print("[!] Opción inválida. Seleccione un número de 1 a 4.")


if __name__ == "__main__":
    menu()
