import os
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def generar_quiz(tema, cantidad=5):
    """
    Genera preguntas base para repasar un tema académico.
    """
    preguntas = []

    for i in range(1, cantidad + 1):
        preguntas.append(
            f"{i}. Explicá brevemente un concepto importante relacionado con {tema}."
        )

    return "\n".join(preguntas)


def guardar_resumen(tema, contenido):
    """
    Guarda un resumen académico en un archivo .txt dentro de data/resumenes.
    """
    carpeta = os.path.join(BASE_DIR, "data", "resumenes")
    os.makedirs(carpeta, exist_ok=True)

    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

    nombre_limpio = tema.lower()
    nombre_limpio = nombre_limpio.replace(" ", "_")
    nombre_limpio = nombre_limpio.replace("/", "_")
    nombre_limpio = nombre_limpio.replace(":", "_")

    nombre_archivo = f"resumen_{nombre_limpio}_{fecha}.txt"
    ruta = os.path.join(carpeta, nombre_archivo)

    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(f"Tema: {tema}\n")
        archivo.write(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        archivo.write("\nResumen:\n")
        archivo.write(contenido)

    return f"Resumen guardado correctamente en: {ruta}"