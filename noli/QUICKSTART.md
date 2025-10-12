# Guía de Inicio Rápido - Noli

Esta guía te ayudará a poner en marcha Noli en menos de 5 minutos.

## Paso 1: Requisitos Previos

Antes de comenzar, asegúrate de tener:

- **Python 3.11 o superior** instalado
- **Micrófono** funcional (para reconocimiento de voz)
- **Conexión a internet** (para la API de Groq)

## Paso 2: Instalación Automática

### En Linux/macOS:

```bash
cd noli
chmod +x setup.sh
./setup.sh
```

### En Windows:

```cmd
cd noli
setup.bat
```

El script de instalación:
- Crea un entorno virtual
- Instala todas las dependencias
- Configura la estructura de directorios
- Crea el archivo de configuración

## Paso 3: Configurar API Key de Groq

1. **Obtén tu API key gratuita:**
   - Visita [console.groq.com](https://console.groq.com)
   - Crea una cuenta o inicia sesión
   - Ve a "API Keys" y genera una nueva clave

2. **Configura la clave en Noli:**
   - Abre el archivo `.env` en el directorio de Noli
   - Reemplaza `tu_clave_aqui` con tu API key real:
   ```
   GROQ_API_KEY=gsk_tu_clave_real_aqui
   ```

## Paso 4: Ejecutar Noli

### En Linux/macOS:

```bash
source venv/bin/activate
python main.py
```

### En Windows:

```cmd
venv\Scripts\activate
python main.py
```

## Paso 5: Usar Noli

### Interfaz Gráfica

Cuando se abra la ventana de Noli:

1. **Modo Texto:**
   - Escribe tu comando en el campo de entrada
   - Presiona Enter o haz clic en "Enviar"

2. **Modo Voz:**
   - Haz clic en "🎤 Activar Voz"
   - Di "Noli" para activar el asistente
   - Habla tu comando después del tono

### Ejemplos de Comandos

**Gestión de Archivos:**
```
"Crea un archivo llamado notas.txt"
"Busca archivos PDF en Documentos"
"Elimina el archivo temporal.log"
```

**Control de Aplicaciones:**
```
"Abre Chrome"
"Cierra Notepad"
"Lista las aplicaciones en ejecución"
```

**Navegación Web:**
```
"Abre Google"
"Busca el clima en Madrid"
"Navega a youtube.com"
```

**Información del Sistema:**
```
"¿Cuál es el uso de CPU?"
"¿Cuánta RAM estoy usando?"
"¿Cuánto espacio libre tengo?"
```

**Conversación:**
```
"Hola Noli, ¿cómo estás?"
"¿Qué puedes hacer?"
"Cuéntame un chiste"
```

## Solución de Problemas Rápida

### Error: "No module named 'groq'"
```bash
pip install -r requirements.txt
```

### Error: "No se encontró una voz en español"
Instala voces TTS en tu sistema operativo:
- **Windows:** Configuración → Hora e idioma → Voz
- **Linux:** `sudo apt-get install espeak espeak-data`
- **macOS:** Preferencias del Sistema → Accesibilidad → Contenido Hablado

### Error: "No se puede acceder al micrófono"
Verifica los permisos de micrófono en la configuración de tu sistema.

### Error: "Invalid API key"
Asegúrate de que tu API key de Groq esté correctamente configurada en `.env`.

## Verificar Instalación

Ejecuta el test de instalación:

```bash
python tests/test_installation.py
```

Este script verificará que todo esté correctamente instalado.

## Próximos Pasos

- Lee el [README.md](README.md) completo para más detalles
- Personaliza la configuración en `.env`
- Explora las capacidades avanzadas de Noli

## Soporte

Si encuentras problemas:
1. Revisa el archivo `README.md` para más información
2. Verifica que todas las dependencias estén instaladas
3. Asegúrate de que tu API key de Groq sea válida

---

**¡Disfruta usando Noli!** 🚀

