# Mesa de Partes Digital-Sismo

Prototipo en Python para la gestión de solicitudes ciudadanas ante un terremoto
de gran magnitud en Lima Metropolitana (curso Fundamentos de Programación, UPN – Grupo 8).

## Qué hace
- Registra solicitudes de emergencia validando DNI (8 dígitos), nombre, distrito de Lima y heridos.
- Clasifica cada caso como CRÍTICO, ALTO o MEDIO y genera un código correlativo (SIS-0001).
- Guarda los datos en `expedientes_sismo.txt` (funciona sin internet).
- Busca expedientes por código y genera un reporte con porcentajes y un gráfico circular por distrito.

## Estructura
| Archivo | Responsabilidad |
|---|---|
| `main.py` | Menú principal |
| `validaciones.py` | `validar_dni()`, `pedir_nombre()`, `pedir_distrito()`, `pedir_heridos()`, `pedir_estado_vivienda()` |
| `prioridades.py` | `calcular_prioridad()` |
| `expedientes.py` | `registrar_solicitud()`, `guardar_en_archivo()`, `cargar_expedientes()`, `buscar_expediente()` |
| `reportes.py` | `generar_reporte()` |

## Ejecutar en Visual Studio Code
1. Instalar Python 3 (marcar "Add Python to PATH") y Visual Studio Code con la extensión Python.
2. Archivo > Abrir carpeta > seleccionar esta carpeta.
3. Abrir `main.py` y pulsar el botón de "play" (Run Python File) de arriba a la derecha.
   También sirve en la terminal: `python main.py` (o `py main.py` en Windows).
4. Opcional, solo para el gráfico: `pip install matplotlib`. Sin matplotlib el programa
   funciona igual y solo omite la imagen .png.
