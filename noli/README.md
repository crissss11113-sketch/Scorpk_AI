# Noli - Asistente Personal Inteligente para PC

**Noli** es un asistente personal avanzado que te permite controlar tu PC mediante voz y texto. Utiliza tecnologías de inteligencia artificial de última generación para comprender comandos en español y ejecutar acciones en tu sistema operativo.

## Características Principales

- ✅ **Activación por Voz**: Di "Noli" para activar el asistente
- ✅ **Reconocimiento de Voz**: Transcripción precisa en español usando Whisper
- ✅ **Procesamiento de Lenguaje Natural**: Comprensión avanzada con Groq y Llama 3.3 70B
- ✅ **Control Total del PC**: Gestión de archivos, aplicaciones y sistema
- ✅ **Interfaz Minimalista**: GUI moderna con PyQt6
- ✅ **Síntesis de Voz**: Respuestas habladas naturales
- ✅ **Multimodal**: Interacción por voz y texto

## Capacidades

### Gestión de Archivos
- Crear, editar, eliminar, mover y copiar archivos
- Buscar archivos por nombre o patrón
- Leer y escribir contenido de archivos

### Control de Aplicaciones
- Abrir y cerrar aplicaciones
- Listar aplicaciones en ejecución
- Cambiar entre ventanas

### Navegación Web
- Abrir URLs en el navegador
- Buscar en Google
- Automatización web con Selenium

### Información del Sistema
- Uso de CPU, RAM y disco
- Información del sistema operativo
- Estado de procesos

### Conversación Natural
- Responder preguntas generales
- Mantener contexto de conversación
- Entender comandos complejos

## Instalación

### Requisitos Previos
- Python 3.11 o superior
- Sistema operativo: Windows, Linux o macOS
- Micrófono para reconocimiento de voz

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
```bash
cd noli
```

2. **Crear un entorno virtual (recomendado)**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```bash
cp .env.example .env
# Edita .env con tu API key de Groq
```

5. **Ejecutar Noli**
```bash
python main.py
```

## Configuración

### API Keys

Noli requiere una API key de Groq para funcionar. Puedes obtenerla gratuitamente en [console.groq.com](https://console.groq.com).

Edita el archivo `.env` y añade tu clave:
```
GROQ_API_KEY=tu_clave_aqui
```

### Detección de Palabra Clave

Por defecto, Noli usa un detector simplificado. Para mejor rendimiento, puedes usar Porcupine de Picovoice:

1. Obtén una API key en [picovoice.ai](https://picovoice.ai)
2. Añade la clave en `.env`:
```
PICOVOICE_ACCESS_KEY=tu_clave_aqui
```
3. Cambia en `src/core/orchestrator.py`:
```python
from ..voice.hotword import HotwordDetector
self.hotword_detector = HotwordDetector(access_key=PICOVOICE_ACCESS_KEY)
```

## Uso

### Interfaz Gráfica

1. Ejecuta `python main.py`
2. Haz clic en "Activar Voz" para habilitar la detección de "Noli"
3. Di "Noli" seguido de tu comando
4. O escribe comandos directamente en el campo de texto

### Ejemplos de Comandos

**Gestión de Archivos:**
- "Noli, crea un archivo llamado notas.txt"
- "Noli, elimina el archivo temporal.txt"
- "Noli, busca archivos PDF en Documentos"

**Control de Aplicaciones:**
- "Noli, abre Chrome"
- "Noli, cierra Notepad"
- "Noli, lista las aplicaciones en ejecución"

**Navegación Web:**
- "Noli, abre Google"
- "Noli, busca el clima en Madrid"

**Información del Sistema:**
- "Noli, cuál es el uso de CPU"
- "Noli, cuánta memoria RAM estoy usando"
- "Noli, cuánto espacio libre tengo en el disco"

**Conversación:**
- "Noli, cuéntame un chiste"
- "Noli, qué puedes hacer"

## Arquitectura del Proyecto

```
noli/
├── src/
│   ├── core/
│   │   ├── orchestrator.py      # Motor principal de coordinación
│   │   └── config.py            # Configuración global
│   ├── voice/
│   │   ├── stt.py               # Speech to Text (Whisper)
│   │   ├── tts.py               # Text to Speech (pyttsx3)
│   │   └── hotword.py           # Detección de "Noli"
│   ├── nlp/
│   │   └── intent_parser.py     # Análisis de intenciones (Groq + LangChain)
│   ├── execution/
│   │   ├── action_executor.py   # Ejecutor de acciones
│   │   ├── file_manager.py      # Gestión de archivos
│   │   ├── app_controller.py    # Control de aplicaciones
│   │   ├── system_info.py       # Información del sistema
│   │   └── web_automation.py    # Automatización web
│   └── ui/
│       └── gui.py               # Interfaz gráfica (PyQt6)
├── data/
│   └── models/                  # Modelos de IA locales
├── tests/
├── main.py                      # Punto de entrada
├── requirements.txt             # Dependencias
├── .env.example                 # Ejemplo de configuración
└── README.md                    # Este archivo
```

## Stack Tecnológico

- **Lenguaje**: Python 3.11+
- **LLM**: Groq API (Llama 3.3 70B)
- **STT**: Whisper Large V3 Turbo (Groq API)
- **TTS**: pyttsx3
- **Hotword**: Porcupine (Picovoice) o detector simplificado
- **NLP**: LangChain
- **GUI**: PyQt6
- **Automatización**: pyautogui, psutil, selenium
- **Base de Datos**: SQLite

## Solución de Problemas

### Error: "No se encontró una voz en español"
Instala voces TTS en español en tu sistema operativo.

**Windows:**
- Configuración → Hora e idioma → Voz → Agregar voces

**Linux:**
```bash
sudo apt-get install espeak espeak-data
```

**macOS:**
- Preferencias del Sistema → Accesibilidad → Contenido Hablado → Voces del Sistema

### Error: "No se puede acceder al micrófono"
Verifica que tu micrófono esté conectado y que la aplicación tenga permisos para acceder a él.

### Error de API Key de Groq
Asegúrate de que tu API key esté correctamente configurada en el archivo `.env`.

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request en el repositorio.

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Créditos

Desarrollado por **Manus AI** utilizando las mejores tecnologías de inteligencia artificial disponibles.

## Soporte

Para preguntas o problemas, por favor abre un issue en el repositorio del proyecto.

---

**¡Disfruta de Noli, tu asistente personal inteligente!** 🚀

