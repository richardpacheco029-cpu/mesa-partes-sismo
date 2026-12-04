"""Registro, almacenamiento en archivo y búsqueda de expedientes."""
import os
from datetime import datetime

import validaciones
from prioridades import calcular_prioridad

CARPETA = os.path.dirname(os.path.abspath(__file__))  # carpeta del programa
NOMBRE_ARCHIVO = "expedientes_sismo.txt"
ARCHIVO = os.path.join(CARPETA, NOMBRE_ARCHIVO)
expedientes = []  # lista de diccionarios (memoria durante la ejecución)


def cargar_expedientes():
    """Lee el archivo de texto y llena la lista al iniciar el programa."""
    expedientes.clear()
    if not os.path.exists(ARCHIVO):
        return
    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = linea.rstrip("\n").split("|")
            if len(datos) != 8:
                continue
            expedientes.append({
                "codigo": datos[0], "dni": datos[1], "nombre": datos[2],
                "distrito": datos[3], "heridos": int(datos[4]),
                "vivienda": datos[5], "prioridad": datos[6], "fecha": datos[7],
            })


def guardar_en_archivo(expediente):
    """Agrega una fila al archivo para que los datos no se pierdan."""
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write("|".join([
            expediente["codigo"], expediente["dni"], expediente["nombre"],
            expediente["distrito"], str(expediente["heridos"]),
            expediente["vivienda"], expediente["prioridad"], expediente["fecha"],
        ]) + "\n")


def generar_codigo():
    """Genera el código correlativo SIS-0001, SIS-0002, ..."""
    return "SIS-" + str(len(expedientes) + 1).zfill(4)


def registrar_solicitud():
    """Captura los datos de la emergencia y guarda el expediente."""
    print("\n--- REGISTRAR SOLICITUD DE EMERGENCIA ---")
    dni = validaciones.validar_dni()
    nombre = validaciones.pedir_nombre()
    distrito = validaciones.pedir_distrito()
    heridos = validaciones.pedir_heridos()
    vivienda = validaciones.pedir_estado_vivienda()

    expediente = {
        "codigo": generar_codigo(),
        "dni": dni,
        "nombre": nombre,
        "distrito": distrito,
        "heridos": heridos,
        "vivienda": vivienda,
        "prioridad": calcular_prioridad(heridos, vivienda),
        "fecha": datetime.now().strftime("%d-%m-%Y %H:%M"),
    }
    expedientes.append(expediente)
    guardar_en_archivo(expediente)
    print(">> Registro guardado en", NOMBRE_ARCHIVO)
    print(">> Código:", expediente["codigo"],
          "| Prioridad asignada:", expediente["prioridad"])
    return expediente


def buscar_expediente():
    """Búsqueda secuencial por código único (ej. SIS-0001)."""
    print("\n--- BÚSQUEDA DE EXPEDIENTE ---")
    codigo = input("Ingrese código a buscar (ej. SIS-0001): ").strip().upper()
    for exp in expedientes:
        if exp["codigo"] == codigo:
            print("Código    :", exp["codigo"])
            print("DNI       :", exp["dni"])
            print("Nombre    :", exp["nombre"])
            print("Distrito  :", exp["distrito"])
            print("Heridos   :", exp["heridos"])
            print("Vivienda  :", exp["vivienda"])
            print("Prioridad :", exp["prioridad"])
            print("Fecha     :", exp["fecha"])
            return exp
    print("[!] No se encontró ningún expediente con ese código.")
    return None
