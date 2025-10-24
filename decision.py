"""
Decision Layer: Plans the next action based on intent and memory using AI
This layer uses AI to intelligently decide the best action to take.
Includes logging for better error tracing and debugging.
"""

from pydantic import BaseModel
import logging
import os
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class DecisionInput(BaseModel):
    """Input schema for the decision layer"""
    intent: str
    details: dict
    facts: dict

class DecisionOutput(BaseModel):
    """Output schema for the decision layer"""
    action: str
    parameters: dict

def decide(data: DecisionInput) -> DecisionOutput:
    """
    Decide what action to take using AI reasoning
    
    Args:
        data: DecisionInput with intent, details, and facts from memory
        
    Returns:
        DecisionOutput with chosen action and parameters
    """
    logger.info(f"Deciding on intent: {data.intent}")
    logger.info(f"Details: {data.details}")
    logger.info(f"Available facts: {data.facts}")
    
    # Try AI-powered decision making
    try:
        from openai import AzureOpenAI, OpenAI
        
        # Check for Azure OpenAI first
        azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        azure_key = os.getenv("AZURE_OPENAI_API_KEY")
        azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4")
        
        if azure_endpoint and azure_key:
            # Use Azure OpenAI
            client = AzureOpenAI(
                azure_endpoint=azure_endpoint,
                api_key=azure_key,
                api_version="2024-02-15-preview"
            )
            model = azure_deployment
        else:
            # Fall back to regular OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("No API key found")
            client = OpenAI(api_key=api_key)
            model = "gpt-3.5-turbo"
        
        user_prefs = data.details.get("user_prefs", {})
        
        prompt = f"""You are a decision-making AI agent. Based on the user's intent and preferences, decide the best action.

Intent: {data.intent}
Details: {data.details}
User Preferences: {user_prefs}
Memory: {data.facts}

Available actions:
- "remind" - set a reminder
- "provide_info" - answer questions or provide information
- "greet" - respond to greetings
- "show_prefs" - show user preferences
- "chat" - have a conversation

Choose the action and provide parameters as JSON:
{{"action": "<action>", "parameters": {{"response": "<intelligent response considering user preferences>"}} }}"""

        # Adjust parameters based on model
        params = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}]
        }
        # gpt-5-mini doesn't support custom temperature
        if "gpt-5" not in model.lower():
            params["temperature"] = 0.7
        
        response = client.chat.completions.create(**params)
        
        result = json.loads(response.choices[0].message.content)
        logger.info(f"AI Decision: {result['action']}")
        return DecisionOutput(**result)
            
    except ImportError:
        logger.info("OpenAI not available, using rule-based decision")
    except Exception as e:
        logger.warning(f"AI decision failed: {e}, using fallback")
    
    # Fallback rule-based decisions
    user_prefs = data.details.get("user_prefs", {})
    
    if data.intent == "reminder":
        logger.info("Decision: Creating a reminder")
        return DecisionOutput(
            action="remind",
            parameters={
                "what": data.details.get("what", "something"),
                "topic": user_prefs.get("topic", "general"),
                "location": user_prefs.get("location", "unknown"),
                "description": data.details.get("description", "")
            }
        )
    
    elif data.intent == "information":
        logger.info("Decision: Providing information")
        return DecisionOutput(
            action="provide_info",
            parameters={
                "query": data.details.get("query", ""),
                "topic": user_prefs.get("topic", "general"),
                "description": data.details.get("description", "")
            }
        )
    
    elif data.intent == "greeting":
        logger.info("Decision: Responding to greeting")
        return DecisionOutput(
            action="greet",
            parameters={
                "location": user_prefs.get("location", "unknown"),
                "topic": user_prefs.get("topic", "general")
            }
        )
    
    elif data.intent == "show_preferences":
        logger.info("Decision: Showing user preferences")
        return DecisionOutput(
            action="show_prefs",
            parameters=user_prefs
        )
    
    elif data.intent == "conversation":
        logger.info("Decision: Having a conversation")
        return DecisionOutput(
            action="chat",
            parameters={
                "text": data.details.get("text", ""),
                "topic": user_prefs.get("topic", "general")
            }
        )
    
    else:
        logger.warning(f"Unknown intent: {data.intent}")
        return DecisionOutput(
            action="chat",
            parameters={"message": "I'm here to help! Ask me anything."}
        )
