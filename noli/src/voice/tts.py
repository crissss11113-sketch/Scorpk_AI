'''
Módulo de Síntesis de Voz (Text to Speech) para Noli
'''

import pyttsx3

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        self._configure_voice()

    def _configure_voice(self):
        '''Configura la voz a español si está disponible.'''
        voices = self.engine.getProperty('voices')
        for voice in voices:
            # La condición se ha hecho más flexible para cubrir más casos
            if 'spanish' in voice.name.lower() or 'español' in voice.name.lower() or 'es-es' in voice.id.lower() or 'es-mx' in voice.id.lower():
                self.engine.setProperty('voice', voice.id)
                print(f"Voz en español encontrada y configurada: {voice.name}")
                break
        else:
            print("Advertencia: No se encontró una voz en español. Se usará la voz predeterminada.")

        self.engine.setProperty('rate', 160)  # Velocidad de habla
        self.engine.setProperty('volume', 1.0) # Volumen

    def speak(self, text: str):
        '''Convierte el texto proporcionado a voz y lo reproduce.'''
        if not text:
            return
        print(f"Noli dice: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

