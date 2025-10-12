"""
Controlador de Aplicaciones para Noli

Se encarga de abrir y cerrar aplicaciones en el sistema operativo.
"""

import subprocess
import psutil
import os

class AppController:
    def open_app(self, app_name: str) -> str:
        """Abre una aplicación por su nombre o ruta."""
        try:
            if os.name == 'nt':  # Para Windows
                # Intenta iniciar la aplicación directamente
                os.startfile(app_name)
            else:  # Para Linux y macOS
                subprocess.Popen([app_name])
            return f"Abriendo la aplicación '{app_name}'."
        except FileNotFoundError:
            return f"Error: No se pudo encontrar la aplicación '{app_name}'. Verifica que el nombre o la ruta sean correctos."
        except Exception as e:
            return f"Error al abrir la aplicación '{app_name}': {e}"

    def close_app(self, app_name: str) -> str:
        """Cierra una aplicación buscando su proceso por nombre."""
        closed = False
        app_name_lower = app_name.lower()
        # Añadir .exe para Windows para mayor precisión
        if os.name == 'nt' and not app_name_lower.endswith('.exe'):
            app_name_lower += '.exe'

        for proc in psutil.process_iter(['pid', 'name']):
            try:
                if app_name_lower in proc.info['name'].lower():
                    p = psutil.Process(proc.info['pid'])
                    p.terminate()  # Intenta terminar el proceso de forma segura
                    closed = True
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        
        if closed:
            return f"Aplicación '{app_name}' cerrada."
        else:
            return f"No se encontró ningún proceso en ejecución para la aplicación '{app_name}'."

    def list_running_apps(self) -> str:
        """Devuelve una lista de las aplicaciones en ejecución."""
        try:
            processes = {proc.info['name'] for proc in psutil.process_iter(['name']) if proc.info['name']}
            if not processes:
                return "No hay aplicaciones en ejecución."
            return "Aplicaciones en ejecución:\n" + "\n".join(sorted(list(processes)))
        except Exception as e:
            return f"Error al listar las aplicaciones: {e}"

