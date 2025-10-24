"""
Run the AI Agent with Azure OpenAI configuration
"""
import os
import sys

# Set Azure OpenAI environment variables
os.environ["AZURE_OPENAI_ENDPOINT"] = "https://nmgtestproject-resource.cognitiveservices.azure.com/"
os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"] = "gpt-5-mini"

# Prompt for API key securely
print("=" * 60)
print("🔷 Azure OpenAI Setup")
print("=" * 60)
print()

# Check if API key is already set
if not os.getenv("AZURE_OPENAI_API_KEY"):
    api_key = input("Enter your Azure OpenAI API Key: ").strip()
    if api_key:
        os.environ["AZURE_OPENAI_API_KEY"] = api_key
        print("✅ API Key set!")
    else:
        print("⚠️  No API key provided. Running in demo mode.")
else:
    print("✅ API Key already set!")

print()
print(f"Endpoint: {os.environ['AZURE_OPENAI_ENDPOINT']}")
print(f"Deployment: {os.environ['AZURE_OPENAI_DEPLOYMENT_NAME']}")
print()
print("=" * 60)
print()

# Now import and run the main agent
from main import main

if __name__ == "__main__":
    main()
