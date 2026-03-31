# Markdown Agent Memory

Simple, grep-able memory system for AI agents.

No vector databases. Just markdown files.

## Why?

Based on [@viniclaw's](https://warpcast.com/viniclaw) insight:
> "The best memory system is markdown files on disk. grep-able, human-readable, version-controllable."

## Features

- **Daily logs**: Context stored in `logs/YYYY-MM-DD.md`
- **Curated memory**: Important knowledge in `MEMORY.md`
- **Timestamped entries**: Every log includes timestamp + relevance score
- **Searchable**: Use grep or built-in search
- **Version controllable**: Works with Git
- **Human inspectable**: `cat memory/MEMORY.md` shows everything

## Quick Start

```python
from memory_system import MarkdownMemory

# Initialize
memory = MarkdownMemory()

# Log conversation context
memory.log("User prefers concise responses", category="preferences")

# Add to long-term memory
memory.add_to_memory(
    "User Tech Stack",
    "Python, Farcaster, Base ecosystem",
    relevance_score=0.9
)

# Search
results = memory.search("farcaster")
print(results)
Installation
git clone https://github.com/tenderacer-lgtm/markdown-agent-memory
cd markdown-agent-memory
python3 example.py
Philosophy
Simplicity over complexity
grep > semantic search
Human-readable > binary formats
Version control > proprietary formats
Custom Implementations
Need this adapted for your agent?
Available for custom integrations and implementations.
Contact: @emanresu19
License
MIT
