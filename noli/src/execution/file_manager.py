"""
Gestor de Archivos para Noli

Realiza operaciones de archivos como crear, eliminar, leer, escribir, etc.
"""

from pathlib import Path
import shutil

class FileManager:
    def create_file(self, path: str, content: str = "") -> str:
        """Crea un nuevo archivo en la ruta especificada."""
        try:
            Path(path).write_text(content, encoding='utf-8')
            return f"Archivo '{path}' creado exitosamente."
        except Exception as e:
            return f"Error al crear el archivo '{path}': {e}"

    def delete_file(self, path: str) -> str:
        """Elimina un archivo."""
        try:
            Path(path).unlink()
            return f"Archivo '{path}' eliminado exitosamente."
        except FileNotFoundError:
            return f"Error: El archivo '{path}' no fue encontrado."
        except Exception as e:
            return f"Error al eliminar el archivo '{path}': {e}"

    def read_file(self, path: str) -> str:
        """Lee el contenido de un archivo."""
        try:
            return Path(path).read_text(encoding='utf-8')
        except FileNotFoundError:
            return f"Error: El archivo '{path}' no fue encontrado."
        except Exception as e:
            return f"Error al leer el archivo '{path}': {e}"

    def write_file(self, path: str, content: str) -> str:
        """Escribe (o sobrescribe) contenido en un archivo."""
        try:
            Path(path).write_text(content, encoding='utf-8')
            return f"Contenido escrito en '{path}' exitosamente."
        except Exception as e:
            return f"Error al escribir en el archivo '{path}': {e}"

    def append_to_file(self, path: str, content: str) -> str:
        """Añade contenido al final de un archivo."""
        try:
            with open(path, 'a', encoding='utf-8') as f:
                f.write(content)
            return f"Contenido añadido a '{path}' exitosamente."
        except Exception as e:
            return f"Error al añadir contenido al archivo '{path}': {e}"

    def move_file(self, src: str, dst: str) -> str:
        """Mueve o renombra un archivo."""
        try:
            shutil.move(src, dst)
            return f"Archivo movido de '{src}' a '{dst}'."
        except FileNotFoundError:
            return f"Error: El archivo de origen '{src}' no fue encontrado."
        except Exception as e:
            return f"Error al mover el archivo: {e}"

    def search_files(self, directory: str, pattern: str) -> str:
        """Busca archivos que coincidan con un patrón en un directorio."""
        try:
            results = list(Path(directory).rglob(pattern))
            if not results:
                return f"No se encontraron archivos que coincidan con '{pattern}' en '{directory}'."
            return "Archivos encontrados:\n" + "\n".join(map(str, results))
        except FileNotFoundError:
            return f"Error: El directorio '{directory}' no fue encontrado."
        except Exception as e:
            return f"Error al buscar archivos: {e}"

