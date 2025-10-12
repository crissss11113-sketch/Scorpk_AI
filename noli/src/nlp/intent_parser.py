'''
Analizador de Intenciones para Noli

Utiliza Groq y LangChain para analizar el texto del usuario y extraer la intención, 
la acción y los parámetros.
'''

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from pydantic import BaseModel, Field
from typing import Optional

# Definir la estructura del comando que el LLM debe devolver
class NoliCommand(BaseModel):
    intent: str = Field(description="La intención general del comando, por ejemplo: 'file_management', 'app_control', 'web_browsing', 'system_info', 'conversation'.")
    action: str = Field(description="La acción específica a realizar, por ejemplo: 'create_file', 'open_app', 'search_web', 'get_cpu_usage'.")
    target: Optional[str] = Field(None, description="El objetivo de la acción, como un nombre de archivo, nombre de aplicación o URL.")
    parameters: Optional[dict] = Field({}, description="Parámetros adicionales para la acción, como el contenido de un archivo o un destino para mover un archivo.")
    confidence: float = Field(description="Un puntaje de confianza de 0.0 a 1.0 sobre la corrección del análisis.")
    response_to_user: str = Field(description="Una respuesta en lenguaje natural para el usuario confirmando la acción.")

class IntentParser:
    def __init__(self, api_key: str, model: str):
        self.llm = ChatGroq(model_name=model, groq_api_key=api_key, temperature=0)
        self.parser = JsonOutputParser(pydantic_object=NoliCommand)
        self.prompt = self._create_prompt()
        self.chain = self.prompt | self.llm | self.parser

    def _create_prompt(self) -> ChatPromptTemplate:
        system_prompt = """Eres un experto en analizar comandos de usuario para un asistente de PC llamado Noli. Tu tarea es analizar el texto del usuario y estructurarlo en un formato JSON que Noli pueda entender. El usuario habla en español.

        Debes identificar la intención, la acción, el objetivo y cualquier parámetro. Las intenciones posibles son:
        - 'file_management': para crear, borrar, mover, copiar, leer o escribir archivos.
        - 'app_control': para abrir o cerrar aplicaciones.
        - 'web_browsing': para abrir sitios web o buscar en la web.
        - 'system_info': para obtener información del sistema como el uso de CPU o memoria.
        - 'conversation': para una charla general o si no se puede determinar una acción clara.

        Responde siempre en el formato JSON especificado. La 'response_to_user' debe ser una frase corta y amigable en español confirmando lo que vas a hacer.
        """
        return ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "Analiza el siguiente comando: '{input}'"),
        ])

    def parse_intent(self, user_input: str) -> NoliCommand:
        '''Analiza el texto del usuario y devuelve un objeto NoliCommand.'''
        result = self.chain.invoke({"input": user_input})
        return NoliCommand(**result)

    def generate_final_response(self, user_input: str, execution_result: str) -> str:
        '''Genera una respuesta final para el usuario después de ejecutar una acción.'''
        response_prompt = ChatPromptTemplate.from_messages([
            ("system", "Eres Noli. El usuario te dio un comando, se ejecutó una acción y ahora debes informar el resultado de una manera amigable y natural en español."),
            ("human", "Mi comando fue: '{input}'. El resultado de la acción fue: '{result}'. ¿Cómo me responderías?")
        ])
        response_chain = response_prompt | self.llm | StrOutputParser()
        final_response = response_chain.invoke({
            "input": user_input,
            "result": execution_result
        })
        return final_response

