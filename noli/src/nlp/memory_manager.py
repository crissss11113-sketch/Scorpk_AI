"""
Gestor de Memoria Conversacional para Noli

Mantiene el contexto de las conversaciones y el historial de interacciones.
"""

from langchain.memory import ConversationBufferWindowMemory
from langchain_core.messages import HumanMessage, AIMessage
import sqlite3
from datetime import datetime
from typing import List, Dict

class MemoryManager:
    def __init__(self, db_path: str = "data/noli_history.db", window_size: int = 10):
        """
        Inicializa el gestor de memoria.
        
        Args:
            db_path: Ruta a la base de datos SQLite
            window_size: Número de interacciones a mantener en memoria activa
        """
        self.db_path = db_path
        self.window_size = window_size
        self.memory = ConversationBufferWindowMemory(
            k=window_size,
            return_messages=True,
            memory_key="chat_history"
        )
        self._init_database()

    def _init_database(self):
        """Inicializa la base de datos si no existe."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                user_input TEXT NOT NULL,
                noli_response TEXT NOT NULL,
                intent TEXT,
                action TEXT,
                success BOOLEAN
            )
        """)
        conn.commit()
        conn.close()

    def add_interaction(self, user_input: str, noli_response: str, 
                       intent: str = None, action: str = None, success: bool = True):
        """
        Añade una interacción a la memoria y a la base de datos.
        
        Args:
            user_input: Texto del usuario
            noli_response: Respuesta de Noli
            intent: Intención detectada
            action: Acción ejecutada
            success: Si la acción fue exitosa
        """
        # Añadir a memoria en tiempo real
        self.memory.save_context(
            {"input": user_input},
            {"output": noli_response}
        )
        
        # Guardar en base de datos
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO conversations (timestamp, user_input, noli_response, intent, action, success)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (datetime.now().isoformat(), user_input, noli_response, intent, action, success))
        conn.commit()
        conn.close()

    def get_chat_history(self) -> List[Dict]:
        """Obtiene el historial de chat actual en memoria."""
        history = self.memory.load_memory_variables({})
        return history.get("chat_history", [])

    def get_recent_history(self, limit: int = 10) -> List[Dict]:
        """
        Obtiene el historial reciente de la base de datos.
        
        Args:
            limit: Número de interacciones a recuperar
            
        Returns:
            Lista de diccionarios con el historial
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT timestamp, user_input, noli_response, intent, action, success
            FROM conversations
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        conn.close()
        
        return [
            {
                "timestamp": row[0],
                "user_input": row[1],
                "noli_response": row[2],
                "intent": row[3],
                "action": row[4],
                "success": bool(row[5])
            }
            for row in rows
        ]

    def search_history(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Busca en el historial de conversaciones.
        
        Args:
            query: Término de búsqueda
            limit: Número máximo de resultados
            
        Returns:
            Lista de interacciones que coinciden con la búsqueda
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT timestamp, user_input, noli_response, intent, action, success
            FROM conversations
            WHERE user_input LIKE ? OR noli_response LIKE ?
            ORDER BY id DESC
            LIMIT ?
        """, (f"%{query}%", f"%{query}%", limit))
        rows = cursor.fetchall()
        conn.close()
        
        return [
            {
                "timestamp": row[0],
                "user_input": row[1],
                "noli_response": row[2],
                "intent": row[3],
                "action": row[4],
                "success": bool(row[5])
            }
            for row in rows
        ]

    def clear_memory(self):
        """Limpia la memoria en tiempo real (no afecta la base de datos)."""
        self.memory.clear()

    def get_context_summary(self) -> str:
        """
        Genera un resumen del contexto actual de la conversación.
        
        Returns:
            Resumen textual del contexto
        """
        history = self.get_chat_history()
        if not history:
            return "No hay contexto previo."
        
        summary = "Contexto de la conversación:\n"
        for msg in history[-5:]:  # Últimas 5 interacciones
            if isinstance(msg, HumanMessage):
                summary += f"Usuario: {msg.content}\n"
            elif isinstance(msg, AIMessage):
                summary += f"Noli: {msg.content}\n"
        
        return summary

