import os
import json
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CARPETA_DATA = os.path.join(BASE_DIR, "data")
ARCHIVO_HISTORIAL = os.path.join(CARPETA_DATA, "historial.json")


def guardar_historial(historial):
    """
    Guarda el historial completo de la conversación en un archivo JSON.
    """
    os.makedirs(CARPETA_DATA, exist_ok=True)

    datos = {
        "fecha_guardado": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "historial": historial
    }

    with open(ARCHIVO_HISTORIAL, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

    return ARCHIVO_HISTORIAL


def cargar_historial():
    """
    Carga el historial guardado si existe.
    Si no existe, devuelve una lista vacía.
    """
    if not os.path.exists(ARCHIVO_HISTORIAL):
        return []

    with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos.get("historial", [])