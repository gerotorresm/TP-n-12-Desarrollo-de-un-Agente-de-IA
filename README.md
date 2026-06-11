# TutorIA Académico

**TutorIA Académico** es un agente inteligente conversacional desarrollado en Python para la materia **Sistemas Inteligentes**.
El objetivo del proyecto es implementar un agente de IA funcional capaz de asistir a estudiantes en temas académicos relacionados con inteligencia artificial, programación, agentes inteligentes, automatizaciones con IA y redes neuronales.

El agente utiliza la **API de Gemini** como modelo de lenguaje y cuenta con memoria de sesión, comandos especiales, herramientas externas y persistencia de historial mediante archivos JSON.

---

## Objetivo del proyecto

Diseñar e implementar un agente de IA funcional utilizando Python y una API de modelo de lenguaje.

El agente debe poder:

* mantener una conversación con el usuario;
* responder dentro de un dominio específico;
* conservar contexto durante la sesión;
* ejecutar herramientas externas;
* guardar información entre sesiones;
* funcionar desde una interfaz por consola.

---

## Dominio del agente

El dominio elegido es el **académico**.

TutorIA Académico está especializado en:

* Sistemas Inteligentes;
* inteligencia artificial;
* agentes inteligentes;
* automatizaciones con IA;
* programación en Python;
* redes neuronales;
* trabajos prácticos e informes académicos.

Si el usuario realiza una consulta fuera del dominio, el agente debe redirigir amablemente la conversación hacia temas académicos o tecnológicos.

---

## Funcionalidades implementadas

### Etapa 1: Agente conversacional básico

* Conexión con la API de Gemini.
* System prompt con personalidad definida.
* Interfaz por consola.
* Historial de conversación durante la sesión.
* Respuestas contextualizadas.

### Etapa 2: Personalidad y robustez

* Personalidad académica clara.
* Respuestas en español.
* Tono paciente, ordenado y orientado al estudio.
* Comando `/salir` para cerrar el agente.
* Comando `/limpiar` para borrar el historial de la sesión.
* Validación de mensajes vacíos.
* Manejo de errores generales.

### Etapa 3: Herramientas externas

El agente cuenta con herramientas propias implementadas en Python:

#### `generar_quiz`

Genera preguntas de repaso sobre un tema académico solicitado por el usuario.

Ejemplo:

```text
Generame un quiz sobre agentes inteligentes
```

#### `guardar_resumen`

Genera y guarda un resumen académico en un archivo `.txt`.

Ejemplo:

```text
Guardar resumen sobre redes neuronales
```

Los resúmenes se guardan en:

```text
data/resumenes/
```

### Etapa 4: Persistencia

El agente guarda el historial de conversación en un archivo JSON al cerrar el programa.

Archivo generado:

```text
data/historial.json
```

Cuando el agente se vuelve a ejecutar, carga el historial anterior y permite continuar con contexto persistente.

---

## Estructura del proyecto

```text
TutorIA-Academico/
│
├── agente.py
├── config.py
├── tools.py
├── memoria.py
├── requirements.txt
├── README.md
│
└── data/
    ├── historial.json
    └── resumenes/
        └── resumenes_generados.txt
```

---

## Descripción de archivos

### `agente.py`

Archivo principal del proyecto.
Contiene el flujo principal del agente, la interacción por consola, la conexión con Gemini, el manejo del historial, los comandos especiales y la decisión de uso de herramientas.

### `config.py`

Contiene la configuración general del agente:

* API key obtenida desde variable de entorno;
* modelo utilizado;
* system prompt;
* personalidad y restricciones del agente.

### `tools.py`

Contiene las herramientas externas del agente:

* generación de quiz;
* guardado de resúmenes en archivos `.txt`.

### `memoria.py`

Contiene las funciones para guardar y cargar el historial persistente del agente usando JSON.

### `requirements.txt`

Incluye las dependencias necesarias para ejecutar el proyecto.

---

## Requisitos

Para ejecutar el proyecto se necesita:

* Python 3.10 o superior;
* entorno virtual de Python;
* una API Key de Gemini;
* librería `google-genai`.

---

## Instalación

Clonar o descargar el proyecto y abrir la carpeta en Visual Studio Code.

Crear un entorno virtual:

```bash
python3 -m venv .venv
```

Activar el entorno virtual en macOS/Linux:

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## Configuración de la API Key

La API key no debe escribirse directamente en el código fuente.

Se debe configurar como variable de entorno:

```bash
export GEMINI_API_KEY="TU_API_KEY"
```

En macOS/Linux, esta variable queda activa solo en la terminal actual.
Si se cierra la terminal, debe configurarse nuevamente antes de ejecutar el agente.

---

## Ejecución

Para iniciar el agente:

```bash
python agente.py
```

Al ejecutarse, aparecerá una interfaz por consola similar a esta:

```text
===================================
 TutorIA Académico
 Agente inteligente académico
===================================
Comandos disponibles:
 /salir   -> terminar el programa
 /limpiar -> borrar el historial de la sesión
===================================
Herramientas disponibles:
 - generar_quiz
 - guardar_resumen
===================================
```

---

## Comandos disponibles

### `/salir`

Cierra el agente y guarda el historial de la conversación en:

```text
data/historial.json
```

### `/limpiar`

Limpia el historial de la sesión actual sin cerrar el programa.

---

## Ejemplos de uso

### Consulta académica

```text
Vos: Qué es un agente inteligente?
```

El agente responde explicando el concepto de agente inteligente, sus componentes y ejemplos.

### Consulta con memoria de sesión

```text
Vos: Explicamelo más simple
```

El agente interpreta que el usuario se refiere a la explicación anterior y responde de forma simplificada.

### Uso de herramienta de quiz

```text
Vos: Generame un quiz sobre agentes inteligentes
```

El agente detecta la intención y utiliza la herramienta `generar_quiz`.

### Uso de herramienta de resumen

```text
Vos: Guardar resumen sobre redes neuronales
```

El agente genera un resumen y lo guarda en la carpeta:

```text
data/resumenes/
```

### Persistencia

Al cerrar con:

```text
/salir
```

el agente guarda el historial.
Al volver a ejecutarlo, carga el historial anterior y muestra un mensaje indicando cuántos mensajes fueron recuperados.

---

## Decisiones de diseño

Se eligió un agente académico porque el proyecto pertenece a la materia Sistemas Inteligentes y permite demostrar de forma clara el uso de IA aplicada a la asistencia educativa.

El agente fue diseñado con una arquitectura simple y modular:

* `agente.py` controla el flujo principal;
* `config.py` separa la configuración;
* `tools.py` agrupa las herramientas externas;
* `memoria.py` gestiona la persistencia.

Esta separación permite que el proyecto sea más ordenado, fácil de mantener y más claro para explicar durante la demo.

---

## Seguridad

La API key se maneja mediante variables de entorno.
No debe subirse al repositorio ni escribirse dentro del código fuente.

Esto evita exponer credenciales privadas y cumple con una buena práctica de seguridad.

---

## Conclusión

TutorIA Académico demuestra cómo un modelo de lenguaje puede integrarse con Python para construir un agente inteligente funcional. El sistema no solo responde preguntas, sino que también conserva contexto, utiliza herramientas externas y guarda información entre sesiones.

El proyecto permite aplicar conceptos centrales de Sistemas Inteligentes, como agentes conversacionales, percepción de entradas, toma de decisiones, actuación mediante herramientas y persistencia de información.
