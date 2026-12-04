"""Validaciones de datos de entrada para Mesa de Partes Digital-Sismo."""
import unicodedata

DISTRITOS_LIMA = [
    "Ancón", "Ate", "Barranco", "Breña", "Carabayllo", "Chaclacayo",
    "Chorrillos", "Cieneguilla", "Comas", "El Agustino", "Independencia",
    "Jesús María", "La Molina", "La Victoria", "Lima", "Lince",
    "Los Olivos", "Lurigancho", "Lurín", "Magdalena del Mar", "Miraflores",
    "Pachacámac", "Pucusana", "Pueblo Libre", "Puente Piedra", "Punta Hermosa",
    "Punta Negra", "Rímac", "San Bartolo", "San Borja", "San Isidro",
    "San Juan de Lurigancho", "San Juan de Miraflores", "San Luis",
    "San Martín de Porres", "San Miguel", "Santa Anita", "Santa María del Mar",
    "Santa Rosa", "Santiago de Surco", "Surquillo", "Villa El Salvador",
    "Villa María del Triunfo",
]

ESTADOS_VIVIENDA = ["colapsada", "inhabitable", "leve"]


def sin_tildes(texto):
    """Quita las tildes y pasa a minúsculas (Rímac -> rimac)."""
    normal = unicodedata.normalize("NFD", texto)
    return "".join(c for c in normal if unicodedata.category(c) != "Mn").lower()


def validar_dni():
    """Pide el DNI por teclado hasta que tenga exactamente 8 dígitos."""
    while True:
        dni = input("Ingrese DNI (8 dígitos): ").strip()
        if len(dni) == 8 and dni.isdigit():
            return dni
        print("[!] DNI inválido: deben ser exactamente 8 dígitos numéricos.")


def pedir_nombre():
    """Pide el nombre completo; no acepta vacío ni números."""
    while True:
        nombre = input("Ingrese nombre completo: ").strip()
        solo_letras = nombre.replace(" ", "").isalpha()
        if len(nombre) >= 3 and solo_letras:
            return nombre.title()
        print("[!] Nombre inválido: use solo letras (mínimo 3 caracteres).")


def pedir_distrito():
    """Verifica que el distrito pertenezca a Lima Metropolitana."""
    while True:
        texto = sin_tildes(input("Ingrese distrito de Lima: ").strip())
        for distrito in DISTRITOS_LIMA:
            if sin_tildes(distrito) == texto:
                return distrito
        print("[!] Distrito no pertenece a Lima Metropolitana.")


def pedir_heridos():
    """Pide el número de heridos o personas afectadas (entero >= 0)."""
    while True:
        try:
            heridos = int(input("Ingrese número de heridos o personas afectadas: "))
        except ValueError:
            print("[!] Ingrese solo números enteros.")
            continue
        if heridos < 0:
            print("[!] La cantidad no puede ser negativa.")
        else:
            return heridos


def pedir_estado_vivienda():
    """Pide el estado de la vivienda: colapsada, inhabitable o leve."""
    while True:
        estado = input("Estado de la vivienda (colapsada/inhabitable/leve): ").strip().lower()
        if estado in ESTADOS_VIVIENDA:
            return estado
        print("[!] Opción inválida. Escriba: colapsada, inhabitable o leve.")
