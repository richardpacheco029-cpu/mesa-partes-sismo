"""Reglas de prioridad para clasificar las solicitudes de emergencia."""


def calcular_prioridad(heridos, estado_vivienda):
    """Devuelve CRÍTICO, ALTO o MEDIO según heridos y daño de la vivienda.

    - CRÍTICO: 5 o más heridos.
    - ALTO:    al menos 1 herido, o vivienda colapsada.
    - MEDIO:   demás casos (daños materiales leves).
    """
    if heridos >= 5:
        return "CRÍTICO"
    elif heridos > 0 or estado_vivienda == "colapsada":
        return "ALTO"
    else:
        return "MEDIO"


def orden_de_urgencia(prioridad):
    """Número para ordenar: 0 es lo más urgente."""
    niveles = ["CRÍTICO", "ALTO", "MEDIO"]
    return niveles.index(prioridad)
