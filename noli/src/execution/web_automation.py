"""
Módulo de Automatización Web para Noli

Utiliza Selenium para controlar un navegador web.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

class WebAutomation:
    def __init__(self):
        self.driver = None

    def _initialize_driver(self):
        """Inicializa el WebDriver si aún no está activo."""
        if self.driver is None:
            try:
                self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
            except Exception as e:
                return f"Error al inicializar el navegador: {e}"

    def open_browser(self, url: str) -> str:
        """Abre un navegador y navega a la URL especificada."""
        self._initialize_driver()
        if isinstance(self.driver, str): # Error en la inicialización
            return self.driver
        try:
            self.driver.get(url)
            return f"Navegador abierto en la URL: {url}"
        except Exception as e:
            return f"Error al abrir la URL {url}: {e}"

    def search_google(self, query: str) -> str:
        """Abre Google y realiza una búsqueda."""
        self._initialize_driver()
        if isinstance(self.driver, str):
            return self.driver
        try:
            self.driver.get("https://www.google.com")
            search_box = self.driver.find_element(By.NAME, "q")
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            return f"Buscando en Google: ‘{query}’"
        except Exception as e:
            return f"Error al buscar en Google: {e}"

    def close_browser(self) -> str:
        """Cierra el navegador si está abierto."""
        if self.driver:
            try:
                self.driver.quit()
                self.driver = None
                return "Navegador cerrado."
            except Exception as e:
                return f"Error al cerrar el navegador: {e}"
        return "El navegador no estaba abierto."

