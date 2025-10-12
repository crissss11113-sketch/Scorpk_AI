"""
Interfaz Gráfica de Usuario (GUI) para Noli

Utiliza PyQt6 para crear una interfaz minimalista y moderna.
"""

import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QTextEdit, 
                             QLineEdit, QPushButton, QLabel)
from PyQt6.QtCore import Qt

class NoliGUI(QWidget):
    def __init__(self, orchestrator):
        super().__init__()
        self.orchestrator = orchestrator
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Noli - Asistente Personal')
        self.setGeometry(100, 100, 400, 500)

        # Layout principal
        layout = QVBoxLayout()

        # Área de conversación
        self.conversation_area = QTextEdit()
        self.conversation_area.setReadOnly(True)
        layout.addWidget(self.conversation_area)

        # Línea de entrada de texto
        self.input_line = QLineEdit()
        self.input_line.setPlaceholderText('Escribe un comando...')
        self.input_line.returnPressed.connect(self.send_command)
        layout.addWidget(self.input_line)

        # Botón de enviar
        self.send_button = QPushButton('Enviar')
        self.send_button.clicked.connect(self.send_command)
        layout.addWidget(self.send_button)

        # Botón para activar/desactivar escucha por voz
        self.voice_button = QPushButton('Activar Voz')
        self.voice_button.setCheckable(True)
        self.voice_button.clicked.connect(self.toggle_voice_listening)
        layout.addWidget(self.voice_button)

        self.setLayout(layout)

    def send_command(self):
        """Envía el comando de texto al orquestador."""
        user_input = self.input_line.text()
        if user_input:
            self.add_message_to_conversation(f"Tú: {user_input}")
            self.input_line.clear()
            # Simulación de la respuesta de Noli
            # En la implementación real, esto vendría del orquestador
            self.orchestrator.handle_command_from_text(user_input)
            # La respuesta del orquestador se debería mostrar aquí
            # self.add_message_to_conversation(f"Noli: {response}")

    def toggle_voice_listening(self):
        """Activa o desactiva la escucha por voz."""
        if self.voice_button.isChecked():
            self.voice_button.setText('Desactivar Voz')
            self.orchestrator.start_listening()
            self.add_message_to_conversation("Noli: Escuchando por voz...")
        else:
            self.voice_button.setText('Activar Voz')
            self.orchestrator.stop_listening()
            self.add_message_to_conversation("Noli: Escucha por voz desactivada.")

    def add_message_to_conversation(self, message):
        """Añade un mensaje al área de conversación."""
        self.conversation_area.append(message)

# Para pruebas directas de la GUI
if __name__ == '__main__':
    # Se necesita un orquestador falso para las pruebas
    class MockOrchestrator:
        def handle_command_from_text(self, text): print(f"Comando: {text}")
        def start_listening(self): print("Start listening")
        def stop_listening(self): print("Stop listening")

    app = QApplication(sys.argv)
    gui = NoliGUI(MockOrchestrator())
    gui.show()
    sys.exit(app.exec())

