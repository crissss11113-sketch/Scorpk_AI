#!/bin/bash

echo "=================================================="
echo "  Instalación de Noli - Asistente Personal IA"
echo "=================================================="
echo ""

# Verificar Python
echo "Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 no está instalado. Por favor, instala Python 3.11 o superior."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Python $PYTHON_VERSION encontrado"

# Crear entorno virtual
echo ""
echo "Creando entorno virtual..."
python3 -m venv venv
echo "✓ Entorno virtual creado"

# Activar entorno virtual
echo ""
echo "Activando entorno virtual..."
source venv/bin/activate
echo "✓ Entorno virtual activado"

# Actualizar pip
echo ""
echo "Actualizando pip..."
pip install --upgrade pip
echo "✓ pip actualizado"

# Instalar dependencias
echo ""
echo "Instalando dependencias..."
pip install -r requirements.txt
echo "✓ Dependencias instaladas"

# Crear archivo .env si no existe
if [ ! -f .env ]; then
    echo ""
    echo "Creando archivo de configuración..."
    cp .env.example .env
    echo "✓ Archivo .env creado"
    echo ""
    echo "⚠️  IMPORTANTE: Edita el archivo .env con tu API key de Groq"
    echo "   Obtén tu clave en: https://console.groq.com"
fi

# Crear directorio de datos
mkdir -p data/models
echo "✓ Directorios de datos creados"

echo ""
echo "=================================================="
echo "  ✓ Instalación completada exitosamente"
echo "=================================================="
echo ""
echo "Para ejecutar Noli:"
echo "  1. Activa el entorno virtual: source venv/bin/activate"
echo "  2. Configura tu API key en .env"
echo "  3. Ejecuta: python main.py"
echo ""

