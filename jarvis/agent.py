"""Core JARVIS Agent - Main orchestrator"""

import json
import logging
from typing import Any, Dict, List, Optional
from datetime import datetime

from jarvis.nlp import NLPEngine
from jarvis.memory import MemoryManager
from jarvis.task_manager import TaskManager
from jarvis.voice import VoiceEngine
from jarvis.system_control import SystemController
from jarvis.knowledge_base import KnowledgeBase

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JarvisAgent:
    """Main JARVIS Agent - orchestrates all modules"""

    def __init__(self, config_path: str = "config.yaml"):
        """Initialize JARVIS Agent"""
        self.name = "JARVIS"
        self.status = "initialized"
        self.config_path = config_path
        
        # Initialize core modules
        self.memory = MemoryManager()
        self.nlp_engine = NLPEngine()
        self.task_manager = TaskManager()
        self.voice_engine = VoiceEngine()
        self.system_controller = SystemController()
        self.knowledge_base = KnowledgeBase()
        
        self.conversation_history: List[Dict[str, str]] = []
        self.active_tasks: List[Dict[str, Any]] = []
        
        logger.info(f"{self.name} initialized successfully")

    def greet(self) -> str:
        """JARVIS greeting"""
        greeting = f"Good day, Sir. I am {self.name}, your personal AI assistant. How may I be of service?"
        self.voice_engine.speak(greeting)
        return greeting

    def listen(self) -> str:
        """Listen for user input (voice or text)"""
        try:
            user_input = self.voice_engine.listen()
            return user_input
        except Exception as e:
            logger.error(f"Error listening: {e}")
            return input("Please enter your command: ")

    def process_command(self, user_input: str) -> str:
        """Process user command through NLP pipeline"""
        logger.info(f"Processing command: {user_input}")
        
        # Store in conversation history
        self.conversation_history.append({"role": "user", "content": user_input})
        
        # Parse intent and entities
        intent = self.nlp_engine.extract_intent(user_input)
        entities = self.nlp_engine.extract_entities(user_input)
        
        logger.info(f"Intent: {intent}, Entities: {entities}")
        
        # Route to appropriate handler
        response = self._route_command(intent, entities, user_input)
        
        # Store response in conversation history
        self.conversation_history.append({"role": "assistant", "content": response})
        
        # Save to memory
        self.memory.store_interaction(user_input, response, intent)
        
        return response

    def _route_command(self, intent: str, entities: Dict[str, Any], user_input: str) -> str:
        """Route command to appropriate handler"""
        
        intent_map = {
            "greeting": self._handle_greeting,
            "task_creation": self._handle_task_creation,
            "task_completion": self._handle_task_completion,
            "query": self._handle_query,
            "system_control": self._handle_system_control,
            "learning": self._handle_learning,
            "schedule": self._handle_scheduling,
        }
        
        handler = intent_map.get(intent, self._handle_general_query)
        return handler(user_input, entities)

    def _handle_greeting(self, user_input: str, entities: Dict[str, Any]) -> str:
        return f"Good day, Sir. What may I assist you with today?"

    def _handle_task_creation(self, user_input: str, entities: Dict[str, Any]) -> str:
        task = self.task_manager.create_task(user_input, entities)
        return f"Task created: {task['name']}. Priority: {task.get('priority', 'normal')}"

    def _handle_task_completion(self, user_input: str, entities: Dict[str, Any]) -> str:
        completed_task = self.task_manager.mark_complete(entities.get('task_id'))
        return f"Task {completed_task} has been marked complete."

    def _handle_query(self, user_input: str, entities: Dict[str, Any]) -> str:
        result = self.knowledge_base.query(user_input)
        return f"According to my knowledge base: {result}"

    def _handle_system_control(self, user_input: str, entities: Dict[str, Any]) -> str:
        action = entities.get('action', '')
        result = self.system_controller.execute(action, entities)
        return f"System action executed: {result}"

    def _handle_learning(self, user_input: str, entities: Dict[str, Any]) -> str:
        self.memory.learn(user_input, entities)
        return "I have learned this for future reference, Sir."

    def _handle_scheduling(self, user_input: str, entities: Dict[str, Any]) -> str:
        event = self.task_manager.schedule_event(user_input, entities)
        return f"Event scheduled: {event['name']} at {event['time']}"

    def _handle_general_query(self, user_input: str, entities: Dict[str, Any]) -> str:
        return "I'm processing your request, Sir. Please provide more details."

    def speak(self, message: str) -> None:
        """Speak response aloud"""
        self.voice_engine.speak(message)

    def run(self) -> None:
        """Main run loop for JARVIS"""
        self.greet()
        
        while True:
            try:
                user_input = self.listen()
                
                if user_input.lower() in ["exit", "quit", "goodbye"]:
                    farewell = "Goodbye, Sir. It has been a pleasure serving you."
                    self.speak(farewell)
                    break
                
                response = self.process_command(user_input)
                self.speak(response)
                print(f"\nJARVIS: {response}\n")
                
            except KeyboardInterrupt:
                self.speak("Shutting down, Sir.")
                break
            except Exception as e:
                logger.error(f"Error in main loop: {e}")
                error_msg = "I encountered an error, Sir. Please try again."
                self.speak(error_msg)

    def get_status(self) -> Dict[str, Any]:
        """Get JARVIS status"""
        return {
            "name": self.name,
            "status": self.status,
            "active_tasks": len(self.active_tasks),
            "memory_items": len(self.memory.interactions),
            "conversation_length": len(self.conversation_history),
            "timestamp": datetime.now().isoformat()
        }
