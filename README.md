# AI Agent - Agentic Architecture Project

## 📋 Overview

This project implements an AI agent using a **four-layer agentic architecture** in Python. The agent can understand user input, remember information, make decisions, and take actions - all while personalizing responses based on user preferences.

**🎯 The agent works in two modes:**
1. **Demo Mode** (default): Uses intelligent rule-based logic - perfect for the assignment
2. **AI-Powered Mode** (optional): Integrates with OpenAI GPT for real AI responses

> **Note**: The demo mode meets ALL assignment requirements. The AI mode is an optional enhancement that shows how to integrate real LLMs into the architecture!

## 🏗️ Architecture

The agent is built with four distinct layers:

### 1. **Perception Layer** (`perception.py`)
- **Purpose**: Understands and interprets user input
- **How it works**: Takes raw text and user preferences, extracts the user's intent (e.g., reminder, information request, greeting)
- **Pydantic Models**: 
  - `PerceptionInput`: Contains user text and preferences
  - `PerceptionOutput`: Contains detected intent and extracted details

### 2. **Memory Layer** (`memory.py`)
- **Purpose**: Stores and recalls information across the session
- **How it works**: Maintains a simple key-value store for facts, preferences, and conversation history
- **Pydantic Models**:
  - `MemoryInput`: Contains key-value pair to store
  - `MemoryOutput`: Contains retrieved value (or None if not found)

### 3. **Decision Layer** (`decision.py`)
- **Purpose**: Plans the best action based on intent and memory
- **How it works**: Analyzes the perceived intent and stored facts, then decides what action to execute
- **Pydantic Models**:
  - `DecisionInput`: Contains intent, details, and facts from memory
  - `DecisionOutput`: Contains chosen action and parameters
- **Logging**: Includes comprehensive logging for debugging and error tracing

### 4. **Action Layer** (`action.py`)
- **Purpose**: Executes the planned action
- **How it works**: Takes the decision and performs the actual operation, generating a user-friendly result
- **Pydantic Models**:
  - `ActionInput`: Contains action type and parameters
  - `ActionOutput`: Contains the final result message

### 5. **Main Orchestrator** (`main.py`)
- **Purpose**: Connects all layers and runs the agent
- **How it works**: Collects user preferences at startup, then runs a continuous loop processing user input through all four layers

## 🔧 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- Visual Studio Code (recommended)

### Step-by-Step Installation

1. **Open the project folder in VS Code**
   ```
   Open VS Code → File → Open Folder → Select "agent-project"
   ```

2. **Open the integrated terminal**
   ```
   Terminal → New Terminal (or press Ctrl + `)
   ```

3. **Create a virtual environment**
   ```powershell
   python -m venv venv
   ```

4. **Activate the virtual environment**
   - Windows (PowerShell):
     ```powershell
     .\venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

5. **Install dependencies**
   ```powershell
   pip install pydantic
   ```

## 🚀 How to Run

1. **Make sure your virtual environment is activated** (you should see `(venv)` in your terminal)

2. **Run the agent**
   ```powershell
   python main.py
   ```

3. **Follow the prompts**:
   - Enter your favorite topic (e.g., "AI and technology")
   - Enter your location (e.g., "New York")
   - Start chatting with the agent!

4. **Try these commands**:
   - `Remind me about my meeting`
   - `Tell me about AI`
   - `What are my preferences?`
   - `Hello`
   - `exit` (to quit)

## 🎯 How User Preferences Change Behavior

The agent asks for two preferences at startup:
- **Favorite Topic**: Your area of interest
- **Location**: Where you're from

**These preferences personalize all responses:**

- **Reminders**: Include your topic context
  - Example: "✅ Reminder set for 'meeting' (related to your interest in AI and technology)"

- **Information Requests**: Are filtered through your topic preference
  - Example: "Based on your interest in 'AI and technology', here's what I found..."

- **Greetings**: Acknowledge your location
  - Example: "I see you're from New York. Nice to meet you!"

- **All Responses**: The agent "remembers" your preferences throughout the session

## 🔍 How Pydantic is Used

**Pydantic** is a Python library for data validation using type hints. Every layer uses Pydantic models:

- **Type Safety**: Ensures data passed between layers has the correct structure
- **Validation**: Automatically validates input data
- **Clear Contracts**: Each layer has well-defined input/output schemas

**Example from perception.py:**
```python
class PerceptionInput(BaseModel):
    text: str                    # User's input text
    user_preferences: dict       # User's stored preferences

class PerceptionOutput(BaseModel):
    intent: str                  # Detected intent
    details: dict                # Extracted details
```

All data flowing through the system uses these Pydantic models, making the code robust and maintainable.

## 📊 How Logging is Used

**Logging is implemented in `decision.py`** for better error tracing and debugging:

- **What it logs**: Every decision made by the agent, including the intent, details, and available facts
- **Why it's useful**: 
  - Helps debug issues by showing the agent's reasoning
  - Provides visibility into the decision-making process
  - Enables error tracing when something goes wrong
  
**Example log output:**
```
2025-10-25 14:30:15 - decision - INFO - Deciding on intent: reminder
2025-10-25 14:30:15 - decision - INFO - Details: {'what': 'meeting', 'topic': 'AI'}
2025-10-25 14:30:15 - decision - INFO - Available facts: {'last_intent': 'reminder'}
2025-10-25 14:30:15 - decision - INFO - Decision: Creating a reminder
```

## 📝 Example Session

```
🤖 Welcome to the AI Agent (Agentic Architecture Demo)
============================================================

First, let me learn a bit about you...

What's your favorite topic or area of interest? AI and Machine Learning
What's your location (city/country)? San Francisco

[Memory] Stored: user_topic = AI and Machine Learning
[Memory] Stored: user_location = San Francisco

Great! I'll remember that you're interested in 'AI and Machine Learning' 
and you're from 'San Francisco'.

============================================================
You can now interact with the agent!
Try commands like:
  - 'Remind me about my meeting'
  - 'Tell me about my topic'
  - 'What are my preferences?'
  - 'Hello'
Type 'exit' or 'quit' to stop.
============================================================

You: Hello

------------------------------------------------------------
🔍 [Perception] Analyzing your input...
   Detected intent: greeting
[Memory] Stored: last_intent = greeting
[Memory] Stored: last_query = Hello
[Memory] Recalled: last_intent = greeting
🧠 [Decision] Planning the best response...
   Chosen action: greet
⚡ [Action] Executing...
------------------------------------------------------------

Agent: 👋 Hello! How can I help you today?
I see you're from San Francisco. Nice to meet you!

You: Remind me about my meeting

------------------------------------------------------------
🔍 [Perception] Analyzing your input...
   Detected intent: reminder
[Memory] Stored: last_intent = reminder
[Memory] Stored: last_query = Remind me about my meeting
[Memory] Recalled: last_intent = reminder
🧠 [Decision] Planning the best response...
   Chosen action: remind
⚡ [Action] Executing...
------------------------------------------------------------

Agent: ✅ Reminder set for 'meeting' (related to your interest in 
AI and Machine Learning) at San Francisco

You: What are my preferences?

------------------------------------------------------------
🔍 [Perception] Analyzing your input...
   Detected intent: show_preferences
[Memory] Stored: last_intent = show_preferences
[Memory] Stored: last_query = What are my preferences?
[Memory] Recalled: last_intent = show_preferences
🧠 [Decision] Planning the best response...
   Chosen action: show_prefs
⚡ [Action] Executing...
------------------------------------------------------------

Agent: 📋 Your current preferences:
  • topic: AI and Machine Learning
  • location: San Francisco

You: exit

👋 Goodbye! Thanks for using the AI Agent.

📝 Session Summary - Things I remembered:
  • user_topic: AI and Machine Learning
  • user_location: San Francisco
  • last_intent: show_preferences
  • last_query: What are my preferences?
```

## ✅ Prompt Test Requirements

This project meets all requirements specified in the assignment. See `prompt_test.txt` for a detailed breakdown of how each requirement is satisfied.

**Key Points:**
- ✅ Four separate Python files for each layer, all using Pydantic
- ✅ `main.py` orchestrates everything and collects user preferences
- ✅ Logging implemented in `decision.py`
- ✅ User preferences actively influence all responses
- ✅ Complete documentation with example usage
- ✅ Modular, extensible architecture

## 📁 Project Structure

```
agent-project/
│
├── perception.py       # Layer 1: Understands user input
├── memory.py          # Layer 2: Stores and recalls information
├── decision.py        # Layer 3: Plans actions (with logging)
├── action.py          # Layer 4: Executes actions
├── main.py            # Orchestrates all layers
├── prompt_test.txt    # System prompt and test rubric
├── README.md          # This file
└── venv/              # Virtual environment (created during setup)
```

## 🎥 Demo Video

[Link to YouTube demo video will be added here]

## 📚 Technologies Used

- **Python 3.13**: Main programming language
- **Pydantic 2.12**: Data validation and schema definition
- **Logging**: Built-in Python logging module
- **OpenAI API** (optional): For real AI-powered responses

## 🤖 Want Real AI Responses?

See `AI_SETUP.md` for instructions on enabling OpenAI integration (optional, not required for the assignment).

The agent is designed with a **fallback system**:
- If OpenAI API key is set → Uses GPT for intelligent responses
- If no API key → Uses smart rule-based logic (perfect for demo)

## 👨‍💻 Author

Created for EAG V2 Assignment - Session 6: Agentic Architecture

## 📄 License

This is an educational project created for learning purposes.
