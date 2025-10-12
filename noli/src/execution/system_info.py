"""
Módulo de Información del Sistema para Noli

Proporciona información sobre el uso de CPU, memoria y disco.
"""

import psutil
import platform

class SystemInfo:
    def get_cpu_usage(self) -> str:
        """Devuelve el uso actual de la CPU como un porcentaje."""
        try:
            usage = psutil.cpu_percent(interval=1)
            return f"El uso actual de la CPU es del {usage}%."
        except Exception as e:
            return f"Error al obtener el uso de la CPU: {e}"

    def get_memory_usage(self) -> str:
        """Devuelve el uso actual de la memoria RAM."""
        try:
            mem = psutil.virtual_memory()
            return f"Uso de memoria RAM: {mem.percent}%. Total: {mem.total / (1024**3):.2f} GB, Usado: {mem.used / (1024**3):.2f} GB."
        except Exception as e:
            return f"Error al obtener el uso de la memoria: {e}"

    def get_disk_usage(self, path: str = '/') -> str:
        """Devuelve el uso del disco para una ruta específica."""
        try:
            disk = psutil.disk_usage(path)
            return f"Uso del disco en \'{path}\': {disk.percent}%. Total: {disk.total / (1024**3):.2f} GB, Usado: {disk.used / (1024**3):.2f} GB."
        except FileNotFoundError:
            return f"Error: La ruta de disco \'{path}\' no fue encontrada."
        except Exception as e:
            return f"Error al obtener el uso del disco: {e}"

    def get_system_info(self) -> str:
        """Devuelve información general del sistema operativo."""
        try:
            info = {
                "Sistema Operativo": platform.system(),
                "Versión": platform.version(),
                "Arquitectura": platform.machine(),
                "Procesador": platform.processor(),
            }
            return "Información del sistema:\n" + "\n".join([f"{k}: {v}" for k, v in info.items()])
        except Exception as e:
            return f"Error al obtener la información del sistema: {e}"

