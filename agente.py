from google import genai
from config import GEMINI_API_KEY, MODEL, SYSTEM_PROMPT
from tools import generar_quiz, guardar_resumen
from memoria import guardar_historial, cargar_historial


def crear_cliente():
    """
    Crea el cliente de Gemini usando la API Key guardada
    en la variable de entorno GEMINI_API_KEY.
    """
    if not GEMINI_API_KEY:
        raise ValueError(
            "No se encontró la API Key. "
            "Configurá la variable de entorno GEMINI_API_KEY."
        )

    return genai.Client(api_key=GEMINI_API_KEY)


def detectar_herramienta(mensaje):
    """
    Detecta si el usuario está pidiendo usar una herramienta.
    Esta función representa una capa simple de decisión del agente.
    """
    mensaje_lower = mensaje.lower()

    if "quiz" in mensaje_lower or "preguntas" in mensaje_lower:
        return "generar_quiz"

    palabras_guardar = ["guardar", "guardá", "guarda", "guardame", "guardáme"]

    if any(palabra in mensaje_lower for palabra in palabras_guardar) and "resumen" in mensaje_lower:
        return "guardar_resumen"

    return None


def construir_prompt(historial):
    """
    Construye el prompt completo usando el system prompt y el historial.
    """
    prompt = SYSTEM_PROMPT + "\n\nHistorial de conversación:\n"

    for mensaje in historial:
        if mensaje["role"] == "user":
            prompt += f"Usuario: {mensaje['content']}\n"
        else:
            prompt += f"TutorIA: {mensaje['content']}\n"

    prompt += "\nRespondé como TutorIA Académico:"
    return prompt


def obtener_respuesta(cliente, historial):
    """
    Envía la conversación a Gemini y obtiene una respuesta normal.
    """
    try:
        prompt = construir_prompt(historial)

        respuesta = cliente.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return respuesta.text

    except Exception as error:
        return f"Ocurrió un error al consultar la API de Gemini: {error}"


def generar_respuesta_con_herramienta(cliente, mensaje_usuario, historial):
    """
    Decide si debe responder normalmente o usar una herramienta externa.
    """
    herramienta = detectar_herramienta(mensaje_usuario)

    if herramienta == "generar_quiz":
        tema = mensaje_usuario
        resultado_herramienta = generar_quiz(tema, cantidad=5)

        prompt_final = (
            "El usuario pidió un quiz académico.\n\n"
            f"Pedido del usuario: {mensaje_usuario}\n\n"
            "La herramienta externa generar_quiz devolvió estas preguntas base:\n"
            f"{resultado_herramienta}\n\n"
            "Convertí esas preguntas en un quiz académico claro, prolijo y útil para estudiar. "
            "Agregá una breve introducción y mantené el tono de TutorIA Académico."
        )

        respuesta = cliente.models.generate_content(
            model=MODEL,
            contents=prompt_final
        )

        texto_final = respuesta.text

        historial.append({
            "role": "user",
            "content": mensaje_usuario
        })

        historial.append({
            "role": "assistant",
            "content": texto_final
        })

        return texto_final

    if herramienta == "guardar_resumen":
        tema = mensaje_usuario.replace("guardar", "").replace("Guardar", "")
        tema = tema.replace("guardá", "").replace("Guardá", "")
        tema = tema.replace("guarda", "").replace("Guarda", "")
        tema = tema.replace("guardame", "").replace("Guardame", "")
        tema = tema.replace("guardáme", "").replace("Guardáme", "")
        tema = tema.replace("resumen", "").replace("Resumen", "")
        tema = tema.replace("sobre", "").replace("Sobre", "")
        tema = tema.strip()

        if tema == "":
            tema = "tema_academico"

        prompt_resumen = (
            f"Generá un resumen académico claro, breve y útil para estudiar sobre este tema:\n"
            f"{tema}\n\n"
            "El resumen debe estar en español, ordenado y explicado de manera sencilla."
        )

        respuesta_resumen = cliente.models.generate_content(
            model=MODEL,
            contents=prompt_resumen
        )

        contenido = respuesta_resumen.text
        resultado_herramienta = guardar_resumen(tema, contenido)

        texto_final = (
            f"{contenido}\n\n"
            f"{resultado_herramienta}"
        )

        historial.append({
            "role": "user",
            "content": mensaje_usuario
        })

        historial.append({
            "role": "assistant",
            "content": texto_final
        })

        return texto_final

    historial.append({
        "role": "user",
        "content": mensaje_usuario
    })

    respuesta = obtener_respuesta(cliente, historial)

    historial.append({
        "role": "assistant",
        "content": respuesta
    })

    return respuesta


def mostrar_bienvenida():
    """
    Muestra la presentación inicial del agente.
    """
    print("===================================")
    print(" TutorIA Académico")
    print(" Agente inteligente académico")
    print("===================================")
    print("Comandos disponibles:")
    print(" /salir   -> terminar el programa")
    print(" /limpiar -> borrar el historial de la sesión")
    print("===================================")
    print("Herramientas disponibles:")
    print(" - generar_quiz")
    print(" - guardar_resumen")
    print("===================================\n")


def iniciar_agente():
    """
    Inicia el agente conversacional.
    Carga el historial anterior si existe y lo guarda al salir.
    """
    cliente = crear_cliente()

    # Etapa 4: se carga el historial guardado en data/historial.json
    historial = cargar_historial()

    mostrar_bienvenida()

    if len(historial) > 0:
        print(f"TutorIA: Se cargó un historial anterior con {len(historial)} mensajes.\n")
    else:
        print("TutorIA: No hay historial previo. Empezamos una nueva sesión.\n")

    while True:
        mensaje_usuario = input("Vos: ").strip()

        if mensaje_usuario == "":
            print("TutorIA: Escribí una consulta para poder ayudarte.\n")
            continue

        if mensaje_usuario.lower() == "/salir":
            ruta = guardar_historial(historial)
            print(f"TutorIA: Historial guardado en: {ruta}")
            print("TutorIA: Hasta luego. Éxitos con el estudio.")
            break

        if mensaje_usuario.lower() == "/limpiar":
            historial = []
            print("TutorIA: Historial limpio. Podemos empezar una nueva conversación.\n")
            continue

        try:
            respuesta = generar_respuesta_con_herramienta(
                cliente,
                mensaje_usuario,
                historial
            )

            print(f"\nTutorIA: {respuesta}\n")

        except Exception as error:
            print(f"TutorIA: Ocurrió un error inesperado: {error}\n")


if __name__ == "__main__":
    iniciar_agente()