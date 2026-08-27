"""Task Management System for JARVIS"""

import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class TaskManager:
    """Manages tasks and scheduling for JARVIS"""

    def __init__(self):
        """Initialize Task Manager"""
        self.tasks: Dict[str, Dict[str, Any]] = {}
        self.events: List[Dict[str, Any]] = []
        self.reminders: List[Dict[str, Any]] = []

    def create_task(self, description: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new task"""
        task_id = str(uuid.uuid4())[:8]
        
        task = {
            "id": task_id,
            "description": description,
            "name": metadata.get("name", description[:50]),
            "priority": metadata.get("priority", "normal"),
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "due_date": metadata.get("due_date"),
            "tags": metadata.get("tags", []),
        }
        
        self.tasks[task_id] = task
        logger.info(f"Task created: {task_id} - {task['name']}")
        return task

    def mark_complete(self, task_id: Optional[str]) -> str:
        """Mark task as complete"""
        if task_id and task_id in self.tasks:
            self.tasks[task_id]["status"] = "completed"
            self.tasks[task_id]["completed_at"] = datetime.now().isoformat()
            logger.info(f"Task completed: {task_id}")
            return task_id
        return "unknown_task"

    def get_task(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve task by ID"""
        return self.tasks.get(task_id)

    def list_tasks(self, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """List all tasks, optionally filtered by status"""
        tasks = list(self.tasks.values())
        
        if status:
            tasks = [t for t in tasks if t["status"] == status]
        
        return sorted(tasks, key=lambda x: self._priority_value(x["priority"]), reverse=True)

    def schedule_event(self, description: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Schedule an event"""
        event = {
            "id": str(uuid.uuid4())[:8],
            "name": metadata.get("name", description),
            "description": description,
            "time": metadata.get("time"),
            "date": metadata.get("date"),
            "location": metadata.get("location"),
            "attendees": metadata.get("attendees", []),
            "created_at": datetime.now().isoformat(),
        }
        
        self.events.append(event)
        logger.info(f"Event scheduled: {event['id']} - {event['name']}")
        return event

    def set_reminder(self, task_id: str, reminder_time: str) -> Dict[str, Any]:
        """Set a reminder for a task"""
        reminder = {
            "id": str(uuid.uuid4())[:8],
            "task_id": task_id,
            "reminder_time": reminder_time,
            "created_at": datetime.now().isoformat(),
            "sent": False,
        }
        
        self.reminders.append(reminder)
        logger.info(f"Reminder set for task {task_id}")
        return reminder

    def get_upcoming_tasks(self, days: int = 7) -> List[Dict[str, Any]]:
        """Get tasks due in the next N days"""
        upcoming = []
        now = datetime.now()
        
        for task in self.tasks.values():
            if task["status"] != "completed" and task.get("due_date"):
                try:
                    due_date = datetime.fromisoformat(task["due_date"])
                    if now <= due_date <= now + timedelta(days=days):
                        upcoming.append(task)
                except ValueError:
                    pass
        
        return sorted(upcoming, key=lambda x: x["due_date"])

    def _priority_value(self, priority: str) -> int:
        """Convert priority string to numeric value"""
        priority_map = {"urgent": 4, "high": 3, "normal": 2, "low": 1}
        return priority_map.get(priority, 0)
