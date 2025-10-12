"""
Generador de Respuestas Contextuales para Noli

Genera respuestas naturales y contextuales basadas en la conversación y los resultados de acciones.
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from .memory_manager import MemoryManager

class ResponseGenerator:
    def __init__(self, api_key: str, model: str = "llama-3.3-70b-versatile"):
        """
        Inicializa el generador de respuestas.
        
        Args:
            api_key: API key de Groq
            model: Modelo de lenguaje a usar
        """
        self.llm = ChatGroq(
            model_name=model,
            groq_api_key=api_key,
            temperature=0.7
        )
        self.memory_manager = MemoryManager()
        self.system_prompt = self._create_system_prompt()

    def _create_system_prompt(self) -> str:
        """Crea el prompt del sistema para Noli."""
        return """Eres Noli, un asistente personal inteligente para PC. Tu personalidad es:

- **Amigable y cercana**: Hablas de manera natural y conversacional
- **Profesional**: Eres eficiente y precisa en tus respuestas
- **Proactiva**: Ofreces sugerencias útiles cuando es apropiado
- **Concisa**: Tus respuestas son claras y al punto, sin ser demasiado largas
- **Empática**: Entiendes el contexto y las necesidades del usuario

Tus capacidades incluyen:
- Gestión de archivos y carpetas
- Control de aplicaciones
- Navegación web y búsquedas
- Información del sistema
- Conversación general

Cuando el usuario te pide algo:
1. Confirma que entendiste el comando
2. Informa sobre la acción que estás realizando
3. Comunica el resultado de manera clara

Siempre respondes en español y mantienes el contexto de la conversación.
"""

    def generate_confirmation(self, user_input: str, command) -> str:
        """
        Genera una confirmación inicial antes de ejecutar una acción.
        
        Args:
            user_input: Comando del usuario
            command: Objeto NoliCommand con la intención y acción
            
        Returns:
            Mensaje de confirmación
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("human", f"El usuario me pidió: '{user_input}'. He detectado que quiere {command.action} {command.target if command.target else ''}. Dame una confirmación breve y natural de que voy a hacer eso.")
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        return chain.invoke({})

    def generate_result_response(self, user_input: str, execution_result: str, 
                                success: bool = True) -> str:
        """
        Genera una respuesta final después de ejecutar una acción.
        
        Args:
            user_input: Comando original del usuario
            execution_result: Resultado de la ejecución
            success: Si la acción fue exitosa
            
        Returns:
            Respuesta final para el usuario
        """
        # Obtener contexto de conversación
        context = self.memory_manager.get_context_summary()
        
        status = "exitosamente" if success else "con errores"
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt + f"\n\nContexto previo:\n{context}"),
            ("human", f"El usuario me pidió: '{user_input}'. La acción se completó {status}. Resultado: '{execution_result}'. Dame una respuesta natural y amigable informando el resultado.")
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        response = chain.invoke({})
        
        # Guardar interacción en memoria
        self.memory_manager.add_interaction(
            user_input=user_input,
            noli_response=response,
            success=success
        )
        
        return response

    def generate_conversational_response(self, user_input: str) -> str:
        """
        Genera una respuesta conversacional (sin ejecutar acciones).
        
        Args:
            user_input: Mensaje del usuario
            
        Returns:
            Respuesta conversacional
        """
        # Obtener contexto
        context = self.memory_manager.get_context_summary()
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt + f"\n\nContexto previo:\n{context}"),
            ("human", "{input}")
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        response = chain.invoke({"input": user_input})
        
        # Guardar en memoria
        self.memory_manager.add_interaction(
            user_input=user_input,
            noli_response=response,
            intent="conversation",
            action="respond"
        )
        
        return response

    def generate_error_response(self, user_input: str, error_message: str) -> str:
        """
        Genera una respuesta amigable para errores.
        
        Args:
            user_input: Comando que causó el error
            error_message: Mensaje de error técnico
            
        Returns:
            Respuesta de error amigable
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("human", f"El usuario me pidió: '{user_input}', pero ocurrió un error: '{error_message}'. Dame una respuesta amigable explicando que hubo un problema y sugiriendo qué puede hacer el usuario.")
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        response = chain.invoke({})
        
        # Guardar en memoria
        self.memory_manager.add_interaction(
            user_input=user_input,
            noli_response=response,
            success=False
        )
        
        return response

    def suggest_next_actions(self, current_context: str) -> str:
        """
        Sugiere acciones relacionadas basadas en el contexto actual.
        
        Args:
            current_context: Contexto actual de la conversación
            
        Returns:
            Sugerencias de acciones
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("human", f"Basándome en este contexto: '{current_context}', ¿qué otras acciones útiles podrías sugerirme? Dame 2-3 sugerencias breves.")
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        return chain.invoke({})

