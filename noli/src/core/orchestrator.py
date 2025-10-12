'''
Orquestador Principal de Noli

Coordina todos los módulos, gestiona el flujo de datos y decide qué acciones ejecutar.
'''

from .config import GROQ_API_KEY, MAIN_LLM_MODEL
from ..voice.stt import SpeechToText
from ..voice.tts import TextToSpeech
from ..voice.hotword import SimpleHotwordDetector  # o HotwordDetector si tienes Porcupine
from ..nlp.intent_parser import IntentParser
from ..nlp.response_generator import ResponseGenerator
from ..execution.action_executor import ActionExecutor
import threading

class Orchestrator:
    def __init__(self):
        print("Inicializando Orquestador...")
        self.stt = SpeechToText()
        self.tts = TextToSpeech()
        self.hotword_detector = SimpleHotwordDetector()  # Cambiar a HotwordDetector(access_key) si usas Porcupine
        self.intent_parser = IntentParser(api_key=GROQ_API_KEY, model=MAIN_LLM_MODEL)
        self.response_generator = ResponseGenerator(api_key=GROQ_API_KEY, model=MAIN_LLM_MODEL)
        self.action_executor = ActionExecutor()
        self.is_listening = False
        self.hotword_thread = None

    def start_listening(self):
        '''Comienza a escuchar por la palabra clave.'''
        if self.is_listening:
            print("Orquestador: Ya estoy escuchando.")
            return
        
        print("Orquestador: Escuchando la palabra clave 'Noli'...")
        self.is_listening = True
        
        # Iniciar la detección de hotword en un hilo separado
        self.hotword_thread = threading.Thread(
            target=self.hotword_detector.start,
            args=(self.handle_command_from_voice,),
            daemon=True
        )
        self.hotword_thread.start()

    def stop_listening(self):
        '''Deja de escuchar.'''
        if not self.is_listening:
            print("Orquestador: No estoy escuchando.")
            return
        
        print("Orquestador: Deteniendo la escucha.")
        self.is_listening = False
        self.hotword_detector.stop()

    def handle_command_from_text(self, text_input: str):
        '''Maneja un comando recibido desde la interfaz de texto.'''
        print(f"Orquestador: Comando de texto recibido: '{text_input}'")
        self.process_input(text_input)

    def handle_command_from_voice(self):
        '''Maneja un comando recibido por voz después de la activación.'''
        self.tts.speak("Te escucho")
        command_text = self.stt.listen()
        if command_text:
            print(f"Orquestador: Comando de voz reconocido: '{command_text}'")
            self.process_input(command_text)
        else:
            self.tts.speak("No he podido entenderte. ¿Puedes repetirlo?")

    def process_input(self, user_input: str):
        '''Procesa el input del usuario, sea texto o voz.'''
        try:
            # 1. Analizar la intención del usuario
            command = self.intent_parser.parse_intent(user_input)
            print(f"Orquestador: Intención analizada: {command}")

            # 2. Si es una conversación general, responder directamente
            if command.intent == 'conversation':
                response = self.response_generator.generate_conversational_response(user_input)
                self.tts.speak(response)
                return

            # 3. Generar confirmación inicial
            confirmation = self.response_generator.generate_confirmation(user_input, command)
            self.tts.speak(confirmation)

            # 4. Ejecutar la acción
            execution_result = self.action_executor.execute(command)
            print(f"Orquestador: Resultado de la ejecución: {execution_result}")

            # 5. Determinar si fue exitoso
            success = not execution_result.startswith("Error")

            # 6. Generar y comunicar la respuesta final
            final_response = self.response_generator.generate_result_response(
                user_input, execution_result, success
            )
            self.tts.speak(final_response)

        except Exception as e:
            print(f"Orquestador: Error al procesar el comando: {e}")
            error_response = self.response_generator.generate_error_response(
                user_input, str(e)
            )
            self.tts.speak(error_response)

