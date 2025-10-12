'''
Configuración para Noli
'''

import os
from dotenv import load_dotenv

# Cargar variables de entorno desde un archivo .env
load_dotenv()

# Clave de API de Groq
# GROQ_API_KEY = os.getenv("GROQ_API_KEY", "api key grok")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Palabra de activación
HOTWORD = "noli"

# Modelo de lenguaje principal
MAIN_LLM_MODEL = "llama-3.3-70b-versatile"

# Modelo de STT
STT_MODEL = "whisper-large-v3-turbo"

