"""Memory Management System for JARVIS"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class MemoryManager:
    """Manages JARVIS memory - both short-term and long-term"""

    def __init__(self, storage_path: str = "./data/memory"):
        """Initialize Memory Manager"""
        self.storage_path = storage_path
        self.short_term_memory: List[Dict[str, Any]] = []
        self.long_term_memory: List[Dict[str, Any]] = []
        self.interactions: List[Dict[str, Any]] = []
        self.knowledge_graph: Dict[str, List[str]] = {}
        
        os.makedirs(storage_path, exist_ok=True)
        self._load_long_term_memory()

    def store_interaction(self, user_input: str, response: str, intent: str) -> None:
        """Store user-agent interaction"""
        interaction = {
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "response": response,
            "intent": intent,
        }
        
        self.interactions.append(interaction)
        self.short_term_memory.append(interaction)
        
        # Keep short-term memory limited
        if len(self.short_term_memory) > 50:
            self.short_term_memory.pop(0)
        
        logger.info(f"Interaction stored: {intent}")

    def learn(self, fact: str, metadata: Dict[str, Any]) -> None:
        """Store new learned fact in long-term memory"""
        memory_item = {
            "fact": fact,
            "metadata": metadata,
            "learned_at": datetime.now().isoformat(),
            "confidence": metadata.get("confidence", 0.8),
        }
        
        self.long_term_memory.append(memory_item)
        self._save_long_term_memory()
        logger.info(f"Learned fact: {fact}")

    def recall(self, query: str) -> List[Dict[str, Any]]:
        """Recall memories matching query"""
        results = []
        query_lower = query.lower()
        
        for memory in self.long_term_memory:
            if query_lower in memory["fact"].lower():
                results.append(memory)
        
        return results

    def get_context(self, num_items: int = 5) -> List[Dict[str, Any]]:
        """Get recent context from short-term memory"""
        return self.short_term_memory[-num_items:]

    def update_knowledge_graph(self, subject: str, relations: List[str]) -> None:
        """Update knowledge graph with relationships"""
        if subject not in self.knowledge_graph:
            self.knowledge_graph[subject] = []
        
        self.knowledge_graph[subject].extend(relations)
        logger.info(f"Knowledge graph updated: {subject}")

    def _save_long_term_memory(self) -> None:
        """Persist long-term memory to disk"""
        memory_file = os.path.join(self.storage_path, "long_term_memory.json")
        with open(memory_file, 'w') as f:
            json.dump(self.long_term_memory, f, indent=2)

    def _load_long_term_memory(self) -> None:
        """Load long-term memory from disk"""
        memory_file = os.path.join(self.storage_path, "long_term_memory.json")
        if os.path.exists(memory_file):
            with open(memory_file, 'r') as f:
                self.long_term_memory = json.load(f)
            logger.info(f"Loaded {len(self.long_term_memory)} memories")

    def export_memory(self) -> Dict[str, Any]:
        """Export all memory for analysis"""
        return {
            "short_term": self.short_term_memory,
            "long_term": self.long_term_memory,
            "interactions": self.interactions,
            "knowledge_graph": self.knowledge_graph,
        }
