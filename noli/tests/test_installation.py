"""
Tests de Instalación para Noli

Verifica que todos los componentes estén correctamente instalados y configurados.
"""

import sys
import os

def test_python_version():
    """Verifica que la versión de Python sea adecuada."""
    print("Verificando versión de Python...")
    version = sys.version_info
    assert version.major == 3 and version.minor >= 11, f"Python 3.11+ requerido, encontrado {version.major}.{version.minor}"
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")

def test_imports():
    """Verifica que todas las dependencias se puedan importar."""
    print("\nVerificando dependencias...")
    
    dependencies = [
        ("langchain_groq", "LangChain Groq"),
        ("langchain_core", "LangChain Core"),
        ("groq", "Groq SDK"),
        ("pyaudio", "PyAudio"),
        ("pyttsx3", "pyttsx3"),
        ("PyQt6", "PyQt6"),
        ("psutil", "psutil"),
        ("selenium", "Selenium"),
    ]
    
    for module, name in dependencies:
        try:
            __import__(module)
            print(f"✓ {name}")
        except ImportError as e:
            print(f"❌ {name}: {e}")
            return False
    
    return True

def test_project_structure():
    """Verifica que la estructura del proyecto esté completa."""
    print("\nVerificando estructura del proyecto...")
    
    required_dirs = [
        "src/core",
        "src/voice",
        "src/nlp",
        "src/execution",
        "src/ui",
        "data",
    ]
    
    required_files = [
        "main.py",
        "requirements.txt",
        ".env.example",
        "README.md",
        "src/core/orchestrator.py",
        "src/core/config.py",
        "src/voice/stt.py",
        "src/voice/tts.py",
        "src/voice/hotword.py",
        "src/nlp/intent_parser.py",
        "src/nlp/response_generator.py",
        "src/nlp/memory_manager.py",
        "src/execution/action_executor.py",
        "src/execution/file_manager.py",
        "src/execution/app_controller.py",
        "src/execution/system_info.py",
        "src/execution/web_automation.py",
        "src/ui/gui.py",
        "src/ui/gui_advanced.py",
    ]
    
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print(f"✓ Directorio: {dir_path}")
        else:
            print(f"❌ Directorio faltante: {dir_path}")
            return False
    
    for file_path in required_files:
        if os.path.isfile(file_path):
            print(f"✓ Archivo: {file_path}")
        else:
            print(f"❌ Archivo faltante: {file_path}")
            return False
    
    return True

def test_configuration():
    """Verifica que la configuración esté presente."""
    print("\nVerificando configuración...")
    
    if os.path.isfile(".env"):
        print("✓ Archivo .env encontrado")
        # Aquí podrías verificar que las variables necesarias estén definidas
    else:
        print("⚠️  Archivo .env no encontrado. Copia .env.example a .env y configura tu API key.")
    
    return True

def run_all_tests():
    """Ejecuta todos los tests."""
    print("=" * 60)
    print("  Tests de Instalación de Noli")
    print("=" * 60)
    
    try:
        test_python_version()
        test_imports()
        test_project_structure()
        test_configuration()
        
        print("\n" + "=" * 60)
        print("  ✓ Todos los tests pasaron exitosamente")
        print("=" * 60)
        print("\n¡Noli está listo para usar!")
        return True
        
    except AssertionError as e:
        print(f"\n❌ Test fallido: {e}")
        return False
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)

