#!/usr/bin/env python3
"""
Markdown Agent Memory System
Simple, grep-able, human-readable memory for AI agents
"""

import os
from datetime import datetime
import json

class MarkdownMemory:
    def __init__(self, memory_dir="memory"):
        self.memory_dir = memory_dir
        self.daily_log = f"{memory_dir}/logs/{datetime.now().strftime('%Y-%m-%d')}.md"
        self.curated_memory = f"{memory_dir}/MEMORY.md"
        
        # Create dirs
        os.makedirs(f"{memory_dir}/logs", exist_ok=True)
        
        # Initialize MEMORY.md if doesn't exist
        if not os.path.exists(self.curated_memory):
            with open(self.curated_memory, 'w') as f:
                f.write("# Curated Agent Memory\n\n")
                f.write("Last updated: {}\n\n".format(datetime.now()))
    
    def log(self, context, category="general"):
        """Log to daily markdown file"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        entry = f"""
## [{timestamp}] {category}

{context}

---
"""
        
        with open(self.daily_log, 'a') as f:
            f.write(entry)
    
    def add_to_memory(self, key, value, relevance_score=1.0):
        """Add to curated long-term memory"""
        
        entry = f"""
### {key}
**Relevance:** {relevance_score}  
**Added:** {datetime.now().strftime('%Y-%m-%d')}

{value}

---
"""
        
        with open(self.curated_memory, 'a') as f:
            f.write(entry)
    
    def prune_old_entries(self, days=30):
        """Remove entries older than N days"""
        # Read MEMORY.md
        with open(self.curated_memory, 'r') as f:
            lines = f.readlines()
        
        # Simple pruning logic (you'd make this smarter)
        # For now, just demonstrates the concept
        
        print(f"Pruning entries older than {days} days...")
    
    def search(self, query):
        """Grep-like search across all memory"""
        import subprocess
        
        result = subprocess.run(
            ['grep', '-r', query, self.memory_dir],
            capture_output=True,
            text=True
        )
        
        return result.stdout

# Example usage
if __name__ == "__main__":
    memory = MarkdownMemory()
    
    # Log daily context
    memory.log("User asked about Python async patterns", category="conversation")
    
    # Add to curated memory
    memory.add_to_memory(
        "Python Async Best Practices",
        "Use asyncio.gather() for concurrent operations. Avoid blocking calls in async functions.",
        relevance_score=0.9
    )
    
    # Search
    results = memory.search("async")
    print(results)
