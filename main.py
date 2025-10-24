"""
Main Orchestrator: Connects all four layers of the AI agent
This is the entry point that coordinates perception, memory, decision-making, and action.
"""

from perception import perceive, PerceptionInput
from memory import remember, recall, MemoryInput, get_all_memories
from decision import decide, DecisionInput
from action import perform, ActionInput

def main():
    """
    Main function that runs the AI agent
    """
    print("=" * 60)
    print("🤖 Welcome to the AI Agent (Agentic Architecture Demo)")
    print("=" * 60)
    print()
    
    # Step 1: Ask user for preferences at startup
    print("First, let me learn a bit about you...")
    print()
    
    topic = input("What's your favorite topic or area of interest? ")
    location = input("What's your location (city/country)? ")
    
    user_prefs = {
        "topic": topic,
        "location": location
    }
    
    # Store preferences in memory
    remember(MemoryInput(key="user_topic", value=topic))
    remember(MemoryInput(key="user_location", value=location))
    
    print()
    print(f"Great! I'll remember that you're interested in '{topic}' and you're from '{location}'.")
    print()
    print("=" * 60)
    print("You can now interact with the agent!")
    print("Try commands like:")
    print("  - 'Remind me about my meeting'")
    print("  - 'Tell me about my topic'")
    print("  - 'What are my preferences?'")
    print("  - 'Hello'")
    print("Type 'exit' or 'quit' to stop.")
    print("=" * 60)
    print()
    
    # Step 2: Main interaction loop
    while True:
        user_text = input("You: ")
        
        # Check for exit command
        if user_text.lower().strip() in ["quit", "exit", "bye", "goodbye"]:
            print()
            print("👋 Goodbye! Thanks for using the AI Agent.")
            print()
            # Show final memory state
            all_memories = get_all_memories()
            if all_memories:
                print("📝 Session Summary - Things I remembered:")
                for key, value in all_memories.items():
                    print(f"  • {key}: {value}")
            print()
            break
        
        # Skip empty inputs
        if not user_text.strip():
            continue
        
        print()
        print("-" * 60)
        
        # PERCEPTION LAYER: Understand user input
        print("🔍 [Perception] Analyzing your input...")
        perception_out = perceive(PerceptionInput(text=user_text, user_preferences=user_prefs))
        print(f"   Detected intent: {perception_out.intent}")
        
        # MEMORY LAYER: Store current intent
        remember(MemoryInput(key="last_intent", value=perception_out.intent))
        remember(MemoryInput(key="last_query", value=user_text))
        
        # Recall previous intent
        known = recall("last_intent")
        
        # DECISION LAYER: Plan the action
        print("🧠 [Decision] Planning the best response...")
        decision_out = decide(DecisionInput(
            intent=perception_out.intent,
            details=perception_out.details,
            facts={"last_intent": known.value}
        ))
        print(f"   Chosen action: {decision_out.action}")
        
        # ACTION LAYER: Execute the action
        print("⚡ [Action] Executing...")
        action_out = perform(ActionInput(
            action=decision_out.action,
            parameters=decision_out.parameters
        ))
        
        print("-" * 60)
        print()
        print(f"Agent: {action_out.result}")
        print()

if __name__ == "__main__":
    main()
