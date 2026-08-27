"""Natural Language Processing Engine for JARVIS"""

import re
import logging
from typing import Dict, Any, List
from collections import defaultdict

logger = logging.getLogger(__name__)


class NLPEngine:
    """NLP processing for intent recognition and entity extraction"""

    def __init__(self):
        """Initialize NLP Engine"""
        self.intent_keywords = {
            "greeting": ["hello", "hi", "hey", "good morning", "good afternoon"],
            "task_creation": ["create", "add", "new task", "remind me", "schedule"],
            "task_completion": ["done", "complete", "finished", "mark complete"],
            "query": ["what", "who", "where", "when", "how", "tell me", "search"],
            "system_control": ["open", "close", "start", "stop", "enable", "disable"],
            "learning": ["remember", "learn", "note", "remember that"],
            "schedule": ["schedule", "calendar", "meeting", "appointment"],
        }
        
        self.entity_patterns = {
            "email": r"[\w\.-]+@[\w\.-]+\.\w+",
            "phone": r"\+?\d{1,3}[-.]?\d{1,4}[-.]?\d{1,4}",
            "date": r"\d{1,2}/\d{1,2}/\d{4}|today|tomorrow|next week",
            "time": r"\d{1,2}:\d{2}\s?(AM|PM|am|pm)?",
            "url": r"https?://[^\s]+",
        }

    def extract_intent(self, text: str) -> str:
        """Extract intent from user input"""
        text_lower = text.lower()
        
        for intent, keywords in self.intent_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    logger.info(f"Intent detected: {intent}")
                    return intent
        
        return "query"  # Default intent

    def extract_entities(self, text: str) -> Dict[str, Any]:
        """Extract entities from user input"""
        entities = {}
        
        for entity_type, pattern in self.entity_patterns.items():
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                entities[entity_type] = matches
        
        # Extract custom entities
        entities.update(self._extract_custom_entities(text))
        
        return entities

    def _extract_custom_entities(self, text: str) -> Dict[str, Any]:
        """Extract custom entities specific to task/action"""
        entities = {}
        
        # Priority extraction
        priorities = ["urgent", "high", "medium", "low"]
        for priority in priorities:
            if priority in text.lower():
                entities["priority"] = priority
                break
        
        # Action extraction
        actions = ["remind", "notify", "alert", "open", "close", "start"]
        for action in actions:
            if action in text.lower():
                entities["action"] = action
                break
        
        return entities

    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        return text.lower().split()

    def sentiment_analysis(self, text: str) -> str:
        """Analyze sentiment of text"""
        positive_words = ["good", "great", "excellent", "happy", "love", "awesome"]
        negative_words = ["bad", "terrible", "hate", "sad", "poor", "awful"]
        
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        if pos_count > neg_count:
            return "positive"
        elif neg_count > pos_count:
            return "negative"
        else:
            return "neutral"
