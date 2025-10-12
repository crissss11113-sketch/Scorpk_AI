"""
Ejecutor de Acciones para Noli

Recibe un comando analizado y ejecuta la acción correspondiente en el sistema.
"""

from .file_manager import FileManager
from .app_controller import AppController
from .system_info import SystemInfo
from .web_automation import WebAutomation
from ..nlp.intent_parser import NoliCommand

class ActionExecutor:
    def __init__(self):
        self.file_manager = FileManager()
        self.app_controller = AppController()
        self.system_info = SystemInfo()
        self.web_automation = WebAutomation()
        self.actions = self._map_actions()

    def _map_actions(self) -> dict:
        """Mapea intenciones y acciones a los métodos correspondientes."""
        return {
            'file_management': {
                'create_file': self.file_manager.create_file,
                'delete_file': self.file_manager.delete_file,
                'read_file': self.file_manager.read_file,
                'write_file': self.file_manager.write_file,
                'search_files': self.file_manager.search_files,
                'move_file': self.file_manager.move_file,
            },
            'app_control': {
                'open_app': self.app_controller.open_app,
                'close_app': self.app_controller.close_app,
                'list_running_apps': self.app_controller.list_running_apps,
            },
            'web_browsing': {
                'open_browser': self.web_automation.open_browser,
                'search_web': self.web_automation.search_google,
                'close_browser': self.web_automation.close_browser,
            },
            'system_info': {
                'get_cpu_usage': self.system_info.get_cpu_usage,
                'get_memory_usage': self.system_info.get_memory_usage,
                'get_disk_usage': self.system_info.get_disk_usage,
            },
            'conversation': {
                'respond': lambda **kwargs: "Conversación general, no se requiere acción."
            }
        }

    def execute(self, command: NoliCommand) -> str:
        """Ejecuta un comando y devuelve el resultado como una cadena."""
        try:
            if command.intent in self.actions and command.action in self.actions[command.intent]:
                action_func = self.actions[command.intent][command.action]
                
                # Preparar los argumentos para la función de acción
                kwargs = command.parameters if command.parameters else {}
                if command.target:
                    # El nombre del argumento principal puede variar (path, app_name, url, query)
                    # Se podría mejorar con una configuración más explícita
                    if 'path' in action_func.__code__.co_varnames:
                        kwargs['path'] = command.target
                    elif 'app_name' in action_func.__code__.co_varnames:
                        kwargs['app_name'] = command.target
                    elif 'url' in action_func.__code__.co_varnames:
                        kwargs['url'] = command.target
                    elif 'query' in action_func.__code__.co_varnames:
                        kwargs['query'] = command.target

                return action_func(**kwargs)
            else:
                return f"Error: La acción '{command.action}' con la intención '{command.intent}' no es válida."
        except Exception as e:
            return f"Error al ejecutar la acción '{command.action}': {e}"

