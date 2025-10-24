"""
Memory Layer: Stores and recalls information
This layer maintains a simple key-value store to remember facts and previous interactions.
"""

from pydantic import BaseModel

class MemoryInput(BaseModel):
    """Input schema for storing memories"""
    key: str
    value: str

class MemoryOutput(BaseModel):
    """Output schema for retrieving memories"""
    value: str | None

# Simple in-memory storage (dictionary)
store = {}

def remember(input_data: MemoryInput):
    """
    Store a piece of information in memory
    
    Args:
        input_data: MemoryInput with key and value to store
    """
    store[input_data.key] = input_data.value
    print(f"[Memory] Stored: {input_data.key} = {input_data.value}")

def recall(key: str) -> MemoryOutput:
    """
    Retrieve a piece of information from memory
    
    Args:
        key: The key to look up
        
    Returns:
        MemoryOutput with the stored value, or None if not found
    """
    value = store.get(key)
    if value:
        print(f"[Memory] Recalled: {key} = {value}")
    else:
        print(f"[Memory] No memory found for: {key}")
    return MemoryOutput(value=value)

def get_all_memories() -> dict:
    """
    Get all stored memories
    
    Returns:
        Dictionary of all stored key-value pairs
    """
    return store.copy()
