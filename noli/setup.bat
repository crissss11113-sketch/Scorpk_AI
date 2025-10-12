@echo off
echo ==================================================
echo   Instalacion de Noli - Asistente Personal IA
echo ==================================================
echo.

REM Verificar Python
echo Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python 3 no esta instalado. Por favor, instala Python 3.11 o superior.
    pause
    exit /b 1
)
echo + Python encontrado

REM Crear entorno virtual
echo.
echo Creando entorno virtual...
python -m venv venv
echo + Entorno virtual creado

REM Activar entorno virtual
echo.
echo Activando entorno virtual...
call venv\Scripts\activate.bat
echo + Entorno virtual activado

REM Actualizar pip
echo.
echo Actualizando pip...
python -m pip install --upgrade pip
echo + pip actualizado

REM Instalar dependencias
echo.
echo Instalando dependencias...
pip install -r requirements.txt
echo + Dependencias instaladas

REM Crear archivo .env si no existe
if not exist .env (
    echo.
    echo Creando archivo de configuracion...
    copy .env.example .env
    echo + Archivo .env creado
    echo.
    echo IMPORTANTE: Edita el archivo .env con tu API key de Groq
    echo    Obten tu clave en: https://console.groq.com
)

REM Crear directorio de datos
if not exist data mkdir data
if not exist data\models mkdir data\models
echo + Directorios de datos creados

echo.
echo ==================================================
echo   + Instalacion completada exitosamente
echo ==================================================
echo.
echo Para ejecutar Noli:
echo   1. Activa el entorno virtual: venv\Scripts\activate
echo   2. Configura tu API key en .env
echo   3. Ejecuta: python main.py
echo.
pause

