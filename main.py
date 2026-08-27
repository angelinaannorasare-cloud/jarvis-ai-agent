#!/usr/bin/env python3
"""JARVIS AI Agent - Main Entry Point"""

import sys
import logging
from jarvis.agent import JarvisAgent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Main entry point"""
    try:
        # Initialize JARVIS
        jarvis = JarvisAgent(config_path="config.yaml")
        
        # Print status
        print("="*60)
        print("  JARVIS - Intelligent Personal AI Assistant")
        print("="*60)
        print(f"Status: {jarvis.get_status()}")
        print("="*60)
        print()
        
        # Start main loop
        jarvis.run()
        
    except KeyboardInterrupt:
        print("\n\nShutdown signal received.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
