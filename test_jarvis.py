#!/usr/bin/env python3
"""Test suite for JARVIS Agent"""

import unittest
from jarvis.agent import JarvisAgent
from jarvis.nlp import NLPEngine
from jarvis.memory import MemoryManager
from jarvis.task_manager import TaskManager


class TestNLPEngine(unittest.TestCase):
    """Test NLP Engine"""

    def setUp(self):
        self.nlp = NLPEngine()

    def test_intent_extraction(self):
        """Test intent extraction"""
        intent = self.nlp.extract_intent("Create a new task for tomorrow")
        self.assertEqual(intent, "task_creation")

    def test_entity_extraction(self):
        """Test entity extraction"""
        entities = self.nlp.extract_entities("Send email to user@example.com")
        self.assertIn("email", entities)

    def test_sentiment_analysis(self):
        """Test sentiment analysis"""
        sentiment = self.nlp.sentiment_analysis("I love this!")
        self.assertEqual(sentiment, "positive")


class TestMemoryManager(unittest.TestCase):
    """Test Memory Manager"""

    def setUp(self):
        self.memory = MemoryManager()

    def test_store_interaction(self):
        """Test interaction storage"""
        self.memory.store_interaction("Hello", "Hi there", "greeting")
        self.assertGreater(len(self.memory.interactions), 0)

    def test_learn(self):
        """Test learning"""
        self.memory.learn("Paris is the capital of France", {})
        self.assertGreater(len(self.memory.long_term_memory), 0)


class TestTaskManager(unittest.TestCase):
    """Test Task Manager"""

    def setUp(self):
        self.task_manager = TaskManager()

    def test_create_task(self):
        """Test task creation"""
        task = self.task_manager.create_task("Test task", {"priority": "high"})
        self.assertIn("id", task)
        self.assertEqual(task["status"], "pending")

    def test_mark_complete(self):
        """Test task completion"""
        task = self.task_manager.create_task("Test task", {})
        self.task_manager.mark_complete(task["id"])
        completed_task = self.task_manager.get_task(task["id"])
        self.assertEqual(completed_task["status"], "completed")


class TestJarvisAgent(unittest.TestCase):
    """Test JARVIS Agent"""

    def setUp(self):
        self.jarvis = JarvisAgent()

    def test_initialization(self):
        """Test agent initialization"""
        self.assertEqual(self.jarvis.name, "JARVIS")
        self.assertEqual(self.jarvis.status, "initialized")

    def test_process_command(self):
        """Test command processing"""
        response = self.jarvis.process_command("Hello JARVIS")
        self.assertIsNotNone(response)

    def test_get_status(self):
        """Test status reporting"""
        status = self.jarvis.get_status()
        self.assertIn("name", status)
        self.assertIn("status", status)


if __name__ == "__main__":
    unittest.main()
