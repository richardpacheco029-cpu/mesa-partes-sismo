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

## Ejecutar
```
pip install matplotlib
python main.py
```
