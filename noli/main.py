'''
Noli - Asistente Personal Inteligente para PC

Punto de entrada principal de la aplicación.
'''

import sys
from src.core.orchestrator import Orchestrator
from src.ui.gui_advanced import NoliGUIAdvanced
from PyQt6.QtWidgets import QApplication

def main():
    '''Función principal para iniciar Noli.'''
    print("=" * 50)
    print("Iniciando Noli - Asistente Personal Inteligente")
    print("=" * 50)

    # Crear la aplicación de la GUI
    app = QApplication(sys.argv)
    app.setApplicationName("Noli")
    app.setOrganizationName("Noli AI")

    try:
        # Crear una instancia del orquestador
        print("Inicializando componentes...")
        orchestrator = Orchestrator()
        print("✓ Orquestador inicializado")

        # Crear y mostrar la GUI
        print("Cargando interfaz gráfica...")
        gui = NoliGUIAdvanced(orchestrator)
        gui.show()
        print("✓ Interfaz lista")
        print("\n¡Noli está listo para ayudarte!")
        print("=" * 50)

        # Iniciar el bucle de eventos de la aplicación
        sys.exit(app.exec())
        
    except Exception as e:
        print(f"\n❌ Error al iniciar Noli: {e}")
        print("Por favor, verifica que todas las dependencias estén instaladas.")
        sys.exit(1)

if __name__ == "__main__":
    main()


