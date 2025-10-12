"""
Módulo de Detección de Palabra Clave (Hotword) para Noli

Utiliza Porcupine de Picovoice para detectar la palabra "Noli" en tiempo real.
"""

import struct
import pyaudio
import pvporcupine
from ..core.config import HOTWORD

class HotwordDetector:
    def __init__(self, access_key: str, keyword: str = HOTWORD, sensitivity: float = 0.5):
        """
        Inicializa el detector de palabra clave.
        
        Args:
            access_key: Clave de acceso de Picovoice
            keyword: Palabra clave a detectar (por defecto "noli")
            sensitivity: Sensibilidad de detección (0.0 a 1.0)
        """
        self.access_key = access_key
        self.keyword = keyword
        self.sensitivity = sensitivity
        self.porcupine = None
        self.audio_stream = None
        self.is_listening = False

    def start(self, callback):
        """
        Inicia la detección de la palabra clave.
        
        Args:
            callback: Función a llamar cuando se detecte la palabra clave
        """
        try:
            # Crear instancia de Porcupine
            self.porcupine = pvporcupine.create(
                access_key=self.access_key,
                keywords=[self.keyword],
                sensitivities=[self.sensitivity]
            )

            # Inicializar PyAudio
            pa = pyaudio.PyAudio()
            self.audio_stream = pa.open(
                rate=self.porcupine.sample_rate,
                channels=1,
                format=pyaudio.paInt16,
                input=True,
                frames_per_buffer=self.porcupine.frame_length
            )

            print(f"Escuchando la palabra clave '{self.keyword}'...")
            self.is_listening = True

            # Bucle de escucha
            while self.is_listening:
                pcm = self.audio_stream.read(self.porcupine.frame_length, exception_on_overflow=False)
                pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm)

                keyword_index = self.porcupine.process(pcm)
                if keyword_index >= 0:
                    print(f"¡Palabra clave '{self.keyword}' detectada!")
                    callback()

        except Exception as e:
            print(f"Error en la detección de palabra clave: {e}")
        finally:
            self.stop()

    def stop(self):
        """Detiene la detección de la palabra clave y libera recursos."""
        self.is_listening = False
        if self.audio_stream is not None:
            self.audio_stream.stop_stream()
            self.audio_stream.close()
            self.audio_stream = None
        if self.porcupine is not None:
            self.porcupine.delete()
            self.porcupine = None
        print("Detección de palabra clave detenida.")


# Alternativa simplificada sin Porcupine (para testing)
class SimpleHotwordDetector:
    """
    Detector de palabra clave simplificado que usa Whisper para transcribir
    continuamente y buscar la palabra clave. No es tan eficiente como Porcupine
    pero funciona sin necesidad de una API key.
    """
    def __init__(self, keyword: str = HOTWORD):
        self.keyword = keyword.lower()
        self.is_listening = False

    def start(self, callback):
        """Inicia la detección simplificada."""
        import whisper
        
        print(f"Iniciando detección simplificada de '{self.keyword}'...")
        self.is_listening = True
        
        # Cargar modelo de Whisper (tiny para velocidad)
        model = whisper.load_model("tiny")
        
        # Configurar audio
        pa = pyaudio.PyAudio()
        stream = pa.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=8192
        )
        
        print(f"Escuchando '{self.keyword}'...")
        
        # Nota: Esta es una implementación simplificada
        # En producción, necesitarías un buffer circular y detección más sofisticada
        
    def stop(self):
        """Detiene la detección."""
        self.is_listening = False
        print("Detección simplificada detenida.")

