'''
Módulo de Reconocimiento de Voz (Speech to Text) para Noli
'''

from ..core.config import GROQ_API_KEY, STT_MODEL
from groq import Groq
import pyaudio
import wave

class SpeechToText:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.format = pyaudio.paInt16
        self.channels = 1
        self.rate = 16000
        self.chunk = 1024
        self.record_seconds = 5

    def listen(self) -> str | None:
        '''Graba audio del micrófono y lo transcribe usando la API de Groq.'''
        audio = pyaudio.PyAudio()
        stream = audio.open(format=self.format, channels=self.channels,
                            rate=self.rate, input=True,
                            frames_per_buffer=self.chunk)

        print("Grabando...")
        frames = []
        for _ in range(0, int(self.rate / self.chunk * self.record_seconds)):
            data = stream.read(self.chunk)
            frames.append(data)
        print("Grabación finalizada.")

        stream.stop_stream()
        stream.close()
        audio.terminate()

        # Guardar la grabación en un archivo temporal
        temp_filename = "temp_recording.wav"
        with wave.open(temp_filename, 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(audio.get_sample_size(self.format))
            wf.setframerate(self.rate)
            wf.writeframes(b''.join(frames))

        # Transcribir usando Groq
        try:
            with open(temp_filename, "rb") as file:
                transcription = self.client.audio.transcriptions.create(
                    file=(temp_filename, file.read()),
                    model=STT_MODEL,
                    language="es"
                )
                return transcription.text
        except Exception as e:
            print(f"Error en la transcripción: {e}")
            return None

