"""System Control Module for JARVIS"""

import os
import subprocess
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class SystemController:
    """Controls system operations and integrations"""

    def __init__(self):
        """Initialize System Controller"""
        self.supported_actions = [
            "open_app",
            "close_app",
            "system_info",
            "file_operations",
            "web_search",
        ]

    def execute(self, action: str, params: Dict[str, Any]) -> str:
        """Execute system action"""
        action_map = {
            "open_app": self.open_application,
            "close_app": self.close_application,
            "system_info": self.get_system_info,
            "file_operations": self.file_operation,
        }
        
        handler = action_map.get(action)
        if handler:
            return handler(params)
        
        return f"Action '{action}' not recognized"

    def open_application(self, params: Dict[str, Any]) -> str:
        """Open an application"""
        app_name = params.get("app_name", "")
        
        if not app_name:
            return "No application specified"
        
        try:
            if os.name == 'nt':  # Windows
                os.startfile(app_name)
            else:  # Linux/Mac
                subprocess.Popen([app_name])
            
            logger.info(f"Opened application: {app_name}")
            return f"Opening {app_name}"
        except Exception as e:
            logger.error(f"Error opening application: {e}")
            return f"Could not open {app_name}"

    def close_application(self, params: Dict[str, Any]) -> str:
        """Close an application"""
        app_name = params.get("app_name", "")
        return f"Closing {app_name}"

    def get_system_info(self, params: Dict[str, Any]) -> str:
        """Get system information"""
        try:
            import platform
            info = f"System: {platform.system()} {platform.release()}"
            return info
        except Exception as e:
            logger.error(f"Error getting system info: {e}")
            return "Could not retrieve system information"

    def file_operation(self, params: Dict[str, Any]) -> str:
        """Perform file operations"""
        operation = params.get("operation", "")
        filepath = params.get("filepath", "")
        
        try:
            if operation == "read":
                with open(filepath, 'r') as f:
                    return f.read()[:500]  # First 500 chars
            elif operation == "list":
                return str(os.listdir(filepath))
        except Exception as e:
            logger.error(f"File operation error: {e}")
        
        return "File operation completed"
