#!/usr/bin/env python3
"""
Example: AI Agent with Markdown Memory
"""

from memory_system import MarkdownMemory
import time

def simulate_agent_conversation():
    memory = MarkdownMemory()
    
    print("=== Simulating Agent Conversation ===\n")
    
    # Turn 1
    print("User: What's the weather?")
    memory.log("User asked about weather", category="conversation")
    print("Agent: Let me check...\n")
    time.sleep(1)
    
    # Turn 2
    print("User: Actually, tell me about Python async")
    memory.log("User switched topic to Python async", category="conversation")
    
    # Agent learns something important
    memory.add_to_memory(
        "User's Primary Interest",
        "Python programming, specifically async patterns",
        relevance_score=0.9
    )
    print("Agent: [Explains async...]\n")
    time.sleep(1)
    
    # Turn 3
    print("User: I prefer short answers")
    memory.add_to_memory(
        "Communication Preference",
        "User prefers concise, direct responses. No verbose explanations.",
        relevance_score=0.95
    )
    
    print("\n=== Memory Files Created ===")
    print("✓ Daily log: memory/logs/[today].md")
    print("✓ Curated memory: memory/MEMORY.md")
    print("\nTry: cat memory/MEMORY.md")

if __name__ == "__main__":
    simulate_agent_conversation()
