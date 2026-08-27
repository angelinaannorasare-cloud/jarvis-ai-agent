# JARVIS - Intelligent Personal AI Assistant

**J.A.R.V.I.S** is an advanced AI agent system inspired by the Iron Man universe, designed to be a personal intelligent assistant with natural language understanding, task automation, and system integration.

## Features

✨ **Core Capabilities:**
- 🗣️ **Natural Language Processing** - Understands user intent and extracts entities
- 🧠 **Dual Memory System** - Short-term and persistent long-term memory
- 📋 **Task Management** - Create, track, and complete tasks with priorities
- 🎤 **Voice I/O** - Speech recognition and text-to-speech capabilities
- ⚙️ **System Control** - Integration with system operations and applications
- 📚 **Knowledge Base** - Stores and retrieves learned information
- 📅 **Scheduling** - Event and reminder management
- 🧠 **Continuous Learning** - Learns from interactions over time

## Architecture

```
JARVIS Agent (Main Orchestrator)
├── NLP Engine (Intent & Entity Extraction)
├── Memory Manager (Short & Long-term)
├── Task Manager (Task & Schedule Management)
├── Voice Engine (Speech Recognition & TTS)
├── System Controller (OS Integration)
└── Knowledge Base (Fact Storage & Retrieval)
```

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/angelinaannorasare-cloud/jarvis-ai-agent.git
cd jarvis-ai-agent
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```bash
python main.py
```

### Interactive Mode

Once started, you can interact with JARVIS through text or voice:

```
>>> Hello JARVIS
JARVIS: Good day, Sir. How may I assist you?

>>> Create a task to buy groceries
JARVIS: Task created: buy groceries. Priority: normal

>>> What's my status?
JARVIS: You have 1 pending task.

>>> Goodbye
JARVIS: Goodbye, Sir. It has been a pleasure serving you.
```

## Usage Examples

### Creating Tasks
```python
from jarvis.agent import JarvisAgent

jarvis = JarvisAgent()
response = jarvis.process_command("Create urgent task: Finish project report")
print(response)
```

### Memory & Learning
```python
# JARVIS learns facts
jarvis.process_command("Remember that the API server is at 192.168.1.100")

# And recalls them later
jarvis.process_command("What is the API server address?")
```

### Task Management
```python
# Check upcoming tasks
upcoming = jarvis.task_manager.get_upcoming_tasks(days=7)

# List all pending tasks
pendings = jarvis.task_manager.list_tasks(status="pending")
```

### Voice Interaction
```python
# JARVIS can speak
jarvis.speak("Good morning, Sir")

# And listen for voice commands
command = jarvis.listen()
```

## Module Reference

### NLPEngine
Handles natural language processing:
- Intent extraction (greeting, task creation, queries, etc.)
- Entity extraction (emails, dates, times, URLs, priorities)
- Sentiment analysis
- Tokenization

### MemoryManager
Manages agent memory:
- Short-term memory (limited history)
- Long-term persistent memory
- Interaction storage
- Knowledge graph management

### TaskManager
Handles task and event management:
- Task creation and tracking
- Priority management
- Event scheduling
- Reminder system
- Due date tracking

### VoiceEngine
Handles audio I/O:
- Text-to-speech (pyttsx3)
- Speech recognition (Google API)
- Voice rate and volume control

### SystemController
Manages system integration:
- Application launching
- System information retrieval
- File operations
- OS command execution

### KnowledgeBase
Stores and retrieves knowledge:
- Topic-based knowledge storage
- Persistent storage to disk
- Query capabilities

## Configuration

Edit `config.yaml` to customize JARVIS:

```yaml
agent:
  name: "JARVIS"
  voice_enabled: true
  learning_enabled: true

api:
  model: "gpt-4"
  temperature: 0.7

voice:
  rate: 150
  volume: 0.9
```

## Testing

Run the test suite:

```bash
python -m pytest test_jarvis.py -v
```

Or use unittest:

```bash
python test_jarvis.py
```

## Advanced Features

### Custom Intent Handlers
Extend JARVIS with custom handlers:

```python
def handle_weather(user_input, entities):
    # Custom weather handling
    return "Weather info..."

jarvis.nlp_engine.intent_keywords["weather"] = ["weather", "forecast"]
```

### Persistent Storage
All memories and knowledge are automatically saved to:
- `./data/memory/long_term_memory.json` - Long-term memories
- `./data/knowledge_base.json` - Knowledge base

### Integration with External APIs
Easily integrate with external services:

```python
# Example: Weather API
def get_weather(location):
    # Integration code
    pass
```

## Roadmap

- [ ] Multi-language support
- [ ] Advanced NLP with transformer models
- [ ] Emotional intelligence & personality
- [ ] Integration with smart home systems
- [ ] Calendar sync (Google Calendar, Outlook)
- [ ] Email integration
- [ ] Web scraping capabilities
- [ ] Multi-user support with user profiles
- [ ] GUI interface
- [ ] Mobile app companion

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write/update tests
5. Submit a pull request

## License

MIT License - See LICENSE file for details

## Acknowledgments

Inspired by:
- Marvel's JARVIS / Friday AI systems
- Personal Assistant research
- Open-source AI communities

## Support

For issues, questions, or suggestions:
- GitHub Issues: [Report a bug](https://github.com/angelinaannorasare-cloud/jarvis-ai-agent/issues)
- Discussions: [Start a discussion](https://github.com/angelinaannorasare-cloud/jarvis-ai-agent/discussions)

---

**"At your service, Sir."** - JARVIS
