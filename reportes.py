"""Reporte de urgencia por distrito: tabla de porcentajes y gráfico circular."""
import os

import validaciones
from expedientes import expedientes, CARPETA

NIVELES = ["CRÍTICO", "ALTO", "MEDIO"]
COLORES = ["#c0392b", "#e67e22", "#f1c40f"]


def generar_reporte():
    """Filtra por distrito, calcula el % por nivel y guarda un gráfico .png."""
    print("\n--- ANÁLISIS PORCENTUAL POR DISTRITO ---")
    distrito = validaciones.pedir_distrito()

    del_distrito = [e for e in expedientes if e["distrito"] == distrito]
    total = len(del_distrito)
    if total == 0:
        print("[!] No hay expedientes registrados en", distrito)
        return None

    conteo = []
    for nivel in NIVELES:
        cantidad = 0
        for exp in del_distrito:
            if exp["prioridad"] == nivel:
                cantidad += 1
        conteo.append(cantidad)

    print("\nNivel      Cantidad   Porcentaje")
    for i in range(len(NIVELES)):
        porcentaje = conteo[i] * 100 / total
        print(f"{NIVELES[i]:<10} {conteo[i]:^8} {porcentaje:>9.1f}%")
    print("Total de expedientes:", total)

    return guardar_grafico(distrito, conteo)


def guardar_grafico(distrito, conteo):
    """Guarda el gráfico circular como .png (necesita: pip install matplotlib)."""
    try:
        import matplotlib
        matplotlib.use("Agg")  # guarda la imagen sin abrir ventana
        import matplotlib.pyplot as plt
    except ImportError:
        print("[!] Para el gráfico instale matplotlib: pip install matplotlib")
        return None

    etiquetas = [NIVELES[i] for i in range(len(NIVELES)) if conteo[i] > 0]
    valores = [c for c in conteo if c > 0]
    colores = [COLORES[i] for i in range(len(NIVELES)) if conteo[i] > 0]

    plt.figure(figsize=(6, 6))
    plt.pie(valores, labels=etiquetas, colors=colores, autopct="%1.1f%%", startangle=90)
    plt.title("Nivel de urgencia - " + distrito)
    nombre_png = "grafico_" + distrito.lower().replace(" ", "_") + ".png"
    plt.savefig(os.path.join(CARPETA, nombre_png), dpi=120, bbox_inches="tight")
    plt.close()
    print(">> Gráfico guardado como", nombre_png)
    return nombre_png
