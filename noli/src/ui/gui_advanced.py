"""
Interfaz Gráfica Avanzada para Noli

Una GUI minimalista y moderna con todas las funcionalidades.
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QLineEdit, QPushButton, QLabel, QFrame,
                             QScrollArea, QSplitter)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QColor, QPalette

class NoliWorker(QThread):
    """Worker thread para procesar comandos sin bloquear la UI."""
    response_ready = pyqtSignal(str)
    
    def __init__(self, orchestrator, command):
        super().__init__()
        self.orchestrator = orchestrator
        self.command = command
    
    def run(self):
        """Ejecuta el comando en un hilo separado."""
        try:
            # Aquí se procesaría el comando
            # Por ahora, simulamos una respuesta
            self.response_ready.emit(f"Procesando: {self.command}")
        except Exception as e:
            self.response_ready.emit(f"Error: {str(e)}")

class NoliGUIAdvanced(QMainWindow):
    def __init__(self, orchestrator):
        super().__init__()
        self.orchestrator = orchestrator
        self.is_voice_active = False
        self.init_ui()
        self.apply_styles()

    def init_ui(self):
        """Inicializa la interfaz de usuario."""
        self.setWindowTitle('Noli - Asistente Personal Inteligente')
        self.setGeometry(100, 100, 800, 600)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Título y estado
        self._create_header(main_layout)
        
        # Área de conversación
        self._create_conversation_area(main_layout)
        
        # Área de entrada
        self._create_input_area(main_layout)
        
        # Área de controles
        self._create_control_area(main_layout)

    def _create_header(self, parent_layout):
        """Crea el encabezado con título y estado."""
        header_frame = QFrame()
        header_frame.setFrameShape(QFrame.Shape.StyledPanel)
        header_layout = QHBoxLayout()
        header_frame.setLayout(header_layout)
        
        # Título
        title_label = QLabel("🤖 Noli")
        title_font = QFont("Arial", 24, QFont.Weight.Bold)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Indicador de estado
        self.status_label = QLabel("● Inactivo")
        self.status_label.setStyleSheet("color: gray; font-size: 14px;")
        header_layout.addWidget(self.status_label)
        
        parent_layout.addWidget(header_frame)

    def _create_conversation_area(self, parent_layout):
        """Crea el área de conversación."""
        # Área de texto para mostrar la conversación
        self.conversation_area = QTextEdit()
        self.conversation_area.setReadOnly(True)
        self.conversation_area.setPlaceholderText("La conversación aparecerá aquí...")
        parent_layout.addWidget(self.conversation_area, stretch=1)

    def _create_input_area(self, parent_layout):
        """Crea el área de entrada de texto."""
        input_frame = QFrame()
        input_frame.setFrameShape(QFrame.Shape.StyledPanel)
        input_layout = QHBoxLayout()
        input_frame.setLayout(input_layout)
        
        # Campo de entrada
        self.input_line = QLineEdit()
        self.input_line.setPlaceholderText('Escribe un comando o pregunta...')
        self.input_line.returnPressed.connect(self.send_command)
        input_layout.addWidget(self.input_line, stretch=1)
        
        # Botón de enviar
        self.send_button = QPushButton('Enviar')
        self.send_button.clicked.connect(self.send_command)
        self.send_button.setMinimumWidth(100)
        input_layout.addWidget(self.send_button)
        
        parent_layout.addWidget(input_frame)

    def _create_control_area(self, parent_layout):
        """Crea el área de controles."""
        control_frame = QFrame()
        control_frame.setFrameShape(QFrame.Shape.StyledPanel)
        control_layout = QHBoxLayout()
        control_frame.setLayout(control_layout)
        
        # Botón de voz
        self.voice_button = QPushButton('🎤 Activar Voz')
        self.voice_button.setCheckable(True)
        self.voice_button.clicked.connect(self.toggle_voice_listening)
        self.voice_button.setMinimumHeight(40)
        control_layout.addWidget(self.voice_button)
        
        # Botón de limpiar
        clear_button = QPushButton('🗑️ Limpiar Chat')
        clear_button.clicked.connect(self.clear_conversation)
        clear_button.setMinimumHeight(40)
        control_layout.addWidget(clear_button)
        
        # Botón de historial
        history_button = QPushButton('📋 Historial')
        history_button.clicked.connect(self.show_history)
        history_button.setMinimumHeight(40)
        control_layout.addWidget(history_button)
        
        parent_layout.addWidget(control_frame)

    def apply_styles(self):
        """Aplica estilos a la interfaz."""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 10px;
                margin: 5px;
            }
            QTextEdit {
                border: 1px solid #ddd;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
                background-color: #fafafa;
            }
            QLineEdit {
                border: 2px solid #ddd;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #4CAF50;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:checked {
                background-color: #f44336;
            }
        """)

    def send_command(self):
        """Envía el comando de texto al orquestador."""
        user_input = self.input_line.text().strip()
        if not user_input:
            return
        
        # Mostrar el mensaje del usuario
        self.add_message("Tú", user_input, is_user=True)
        self.input_line.clear()
        
        # Procesar el comando en un hilo separado
        self.orchestrator.handle_command_from_text(user_input)
        
        # Simulación de respuesta (en la implementación real vendría del orchestrator)
        QTimer.singleShot(500, lambda: self.add_message("Noli", "Procesando tu solicitud...", is_user=False))

    def toggle_voice_listening(self):
        """Activa o desactiva la escucha por voz."""
        if self.voice_button.isChecked():
            self.voice_button.setText('🔴 Desactivar Voz')
            self.status_label.setText("● Escuchando")
            self.status_label.setStyleSheet("color: #4CAF50; font-size: 14px;")
            self.is_voice_active = True
            self.orchestrator.start_listening()
            self.add_message("Sistema", "Escucha por voz activada. Di 'Noli' para comenzar.", is_user=False)
        else:
            self.voice_button.setText('🎤 Activar Voz')
            self.status_label.setText("● Inactivo")
            self.status_label.setStyleSheet("color: gray; font-size: 14px;")
            self.is_voice_active = False
            self.orchestrator.stop_listening()
            self.add_message("Sistema", "Escucha por voz desactivada.", is_user=False)

    def add_message(self, sender: str, message: str, is_user: bool = False):
        """Añade un mensaje al área de conversación."""
        color = "#4CAF50" if is_user else "#2196F3"
        if sender == "Sistema":
            color = "#9E9E9E"
        
        formatted_message = f"""
        <div style="margin: 10px 0;">
            <span style="color: {color}; font-weight: bold;">{sender}:</span>
            <span style="color: #333;">{message}</span>
        </div>
        """
        self.conversation_area.append(formatted_message)
        
        # Scroll automático al final
        scrollbar = self.conversation_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def clear_conversation(self):
        """Limpia el área de conversación."""
        self.conversation_area.clear()
        self.add_message("Sistema", "Conversación limpiada.", is_user=False)

    def show_history(self):
        """Muestra el historial de conversaciones."""
        # Aquí se implementaría la visualización del historial desde la base de datos
        self.add_message("Sistema", "Función de historial en desarrollo.", is_user=False)

    def closeEvent(self, event):
        """Maneja el cierre de la ventana."""
        if self.is_voice_active:
            self.orchestrator.stop_listening()
        event.accept()

# Para pruebas directas de la GUI
if __name__ == '__main__':
    class MockOrchestrator:
        def handle_command_from_text(self, text): 
            print(f"Comando: {text}")
        def start_listening(self): 
            print("Start listening")
        def stop_listening(self): 
            print("Stop listening")

    app = QApplication(sys.argv)
    gui = NoliGUIAdvanced(MockOrchestrator())
    gui.show()
    sys.exit(app.exec())

