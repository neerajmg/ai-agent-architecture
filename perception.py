"""
Perception Layer: Understands user input and extracts intent using AI
This layer uses an LLM to intelligently analyze user input and extract intent.
"""

from pydantic import BaseModel
import os
import json

class PerceptionInput(BaseModel):
    """Input schema for the perception layer"""
    text: str
    user_preferences: dict

class PerceptionOutput(BaseModel):
    """Output schema for the perception layer"""
    intent: str
    details: dict

def perceive(input_data: PerceptionInput) -> PerceptionOutput:
    """
    Analyze user input using AI and extract intent
    
    Args:
        input_data: PerceptionInput containing user text and preferences
        
    Returns:
        PerceptionOutput with detected intent and relevant details
    """
    user_prefs = input_data.user_preferences
    
    # Try to use AI if available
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
            print(f"   🔷 Using Azure OpenAI ({model})")
        else:
            # Fall back to regular OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("No API key found")
            client = OpenAI(api_key=api_key)
            model = "gpt-3.5-turbo"
            print(f"   🔷 Using OpenAI ({model})")
        
        prompt = f"""Analyze this user input and determine the intent. User preferences: {user_prefs}

User said: "{input_data.text}"

Classify into one of these intents:
- "reminder" - if asking to remember/remind about something
- "information" - if asking questions or requesting information
- "greeting" - if saying hello/hi
- "show_preferences" - if asking about their stored preferences
- "conversation" - if having a general conversation
- "unknown" - if unclear

Respond with JSON only:
{{"intent": "<intent>", "details": {{"description": "<what they want>"}} }}"""

        # Adjust parameters based on model
        params = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}]
        }
        # gpt-5-mini doesn't support custom temperature
        if "gpt-5" not in model.lower():
            params["temperature"] = 0.3
        
        response = client.chat.completions.create(**params)
        
        result = json.loads(response.choices[0].message.content)
        result["details"]["user_prefs"] = user_prefs
        result["details"]["original_text"] = input_data.text
        
        print(f"   🤖 AI analyzed intent: {result['intent']}")
        return PerceptionOutput(**result)
            
    except ImportError:
        print("   ⚠️  OpenAI not installed, using rule-based fallback")
    except Exception as e:
        print(f"   ⚠️  AI error: {e}, using fallback")
    
    # Fallback to rule-based logic
    text_lower = input_data.text.lower()
    
    if "remind" in text_lower or "reminder" in text_lower:
        what = "event"
        if "meeting" in text_lower:
            what = "meeting"
        elif "appointment" in text_lower:
            what = "appointment"
        
        return PerceptionOutput(
            intent="reminder", 
            details={
                "what": what,
                "description": input_data.text,
                "user_prefs": user_prefs
            }
        )
    
    elif "tell me" in text_lower or "what" in text_lower or "how" in text_lower or "when" in text_lower or "?" in input_data.text:
        return PerceptionOutput(
            intent="information",
            details={
                "query": input_data.text,
                "description": "User asking for information",
                "user_prefs": user_prefs
            }
        )
    
    elif any(word in text_lower for word in ["hello", "hi", "hey", "greetings"]):
        return PerceptionOutput(
            intent="greeting",
            details={
                "description": "User greeting",
                "user_prefs": user_prefs
            }
        )
    
    elif "preference" in text_lower or "my topic" in text_lower or "my location" in text_lower:
        return PerceptionOutput(
            intent="show_preferences",
            details={
                "preferences": user_prefs,
                "user_prefs": user_prefs
            }
        )
    
    else:
        return PerceptionOutput(
            intent="conversation",
            details={
                "text": input_data.text,
                "description": "General conversation",
                "user_prefs": user_prefs
            }
        )
