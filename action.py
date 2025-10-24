"""
Action Layer: Executes the planned action with AI-generated responses
This layer uses AI to generate intelligent, personalized responses.
"""

from pydantic import BaseModel
import os
import json

class ActionInput(BaseModel):
    """Input schema for the action layer"""
    action: str
    parameters: dict

class ActionOutput(BaseModel):
    """Output schema for the action layer"""
    result: str

def perform(input_data: ActionInput) -> ActionOutput:
    """
    Execute the chosen action with AI-powered responses
    
    Args:
        input_data: ActionInput with action type and parameters
        
    Returns:
        ActionOutput with the result of the action
    """
    action = input_data.action
    params = input_data.parameters
    
    # Try AI-powered response generation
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
        
        # Check if there's already an AI-generated response
        if "response" in params and isinstance(params["response"], str) and len(params["response"]) > 20:
            return ActionOutput(result=params["response"])
        
        # Generate AI response based on action
        if action == "provide_info" or action == "chat":
            query = params.get("query", params.get("text", ""))
            topic = params.get("topic", "general")
            
            prompt = f"""You are a helpful AI assistant. The user is interested in '{topic}'.

User asked: {query}

Provide a helpful, concise response (2-3 sentences) that relates to their interest in {topic} when relevant."""

            # Adjust parameters based on model
            params = {
                "model": model,
                "messages": [{"role": "user", "content": prompt}]
            }
            # gpt-5-mini doesn't support custom temperature or max_tokens
            if "gpt-5" not in model.lower():
                params["temperature"] = 0.7
                params["max_tokens"] = 150
            else:
                # Use max_completion_tokens for gpt-5
                params["max_completion_tokens"] = 150
            
            response = client.chat.completions.create(**params)
            
            result = response.choices[0].message.content.strip()
            return ActionOutput(result=f"🤖 {result}")
            
    except ImportError:
        pass
    except Exception as e:
        print(f"   ⚠️  AI response error: {e}, using template")
    
    # Fallback template-based responses
    if action == "remind":
        what = params.get("what", "something")
        topic = params.get("topic", "general")
        location = params.get("location", "unknown")
        
        result = f"✅ Reminder set for '{what}'"
        if topic != "general":
            result += f" (related to your interest in {topic})"
        if location != "unknown":
            result += f" at {location}"
        
        return ActionOutput(result=result)
    
    elif action == "provide_info":
        query = params.get("query", "")
        topic = params.get("topic", "general")
        
        result = f"ℹ️ You asked: {query}\n"
        result += f"Based on your interest in '{topic}', I'd be happy to help!\n"
        result += f"💡 Tip: For real AI responses, set your OPENAI_API_KEY environment variable."
        
        return ActionOutput(result=result)
    
    elif action == "greet":
        location = params.get("location", "unknown")
        topic = params.get("topic", "general")
        greeting = "👋 Hello! How can I help you today?"
        if location != "unknown":
            greeting += f"\nI see you're from {location}. Nice to meet you!"
        if topic != "general":
            greeting += f"\nI know you're interested in {topic}. Feel free to ask me anything about it!"
        
        return ActionOutput(result=greeting)
    
    elif action == "show_prefs":
        prefs_str = "📋 Your current preferences:\n"
        for key, value in params.items():
            prefs_str += f"  • {key}: {value}\n"
        
        return ActionOutput(result=prefs_str)
    
    elif action == "chat":
        text = params.get("text", "")
        topic = params.get("topic", "general")
        message = params.get("message", "")
        
        if message:
            return ActionOutput(result=f"💬 {message}")
        
        result = f"💬 You said: '{text}'\n"
        result += f"I'm a demo AI agent interested in {topic}. "
        result += f"For intelligent conversations, set your OPENAI_API_KEY!"
        
        return ActionOutput(result=result)
    
    else:
        message = params.get("message", "No action taken.")
        return ActionOutput(result=f"❓ {message}")
