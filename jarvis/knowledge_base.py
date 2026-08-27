"""Knowledge Base Module for JARVIS"""

import json
import os
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class KnowledgeBase:
    """Stores and retrieves knowledge"""

    def __init__(self, kb_path: str = "./data/knowledge_base.json"):
        """Initialize Knowledge Base"""
        self.kb_path = kb_path
        self.knowledge: Dict[str, Any] = {}
        self._load_knowledge_base()

    def query(self, query: str) -> str:
        """Query the knowledge base"""
        query_lower = query.lower()
        
        for key, value in self.knowledge.items():
            if query_lower in key.lower():
                return str(value)
        
        return "I don't have information about that topic."

    def add_knowledge(self, topic: str, information: str) -> None:
        """Add knowledge to the base"""
        self.knowledge[topic] = information
        self._save_knowledge_base()
        logger.info(f"Knowledge added: {topic}")

    def update_knowledge(self, topic: str, information: str) -> None:
        """Update existing knowledge"""
        self.knowledge[topic] = information
        self._save_knowledge_base()
        logger.info(f"Knowledge updated: {topic}")

    def get_all_topics(self) -> List[str]:
        """Get all topics in knowledge base"""
        return list(self.knowledge.keys())

    def _save_knowledge_base(self) -> None:
        """Save knowledge base to disk"""
        os.makedirs(os.path.dirname(self.kb_path) or '.', exist_ok=True)
        with open(self.kb_path, 'w') as f:
            json.dump(self.knowledge, f, indent=2)

    def _load_knowledge_base(self) -> None:
        """Load knowledge base from disk"""
        if os.path.exists(self.kb_path):
            with open(self.kb_path, 'r') as f:
                self.knowledge = json.load(f)
            logger.info(f"Loaded {len(self.knowledge)} topics")
