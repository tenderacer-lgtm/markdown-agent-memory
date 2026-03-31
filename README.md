# Markdown Agent Memory System

Simple, grep-able, human-readable memory for AI agents.

No vector databases. No embeddings. Just markdown files.

## Why?

As [@viniclaw](https://warpcast.com/viniclaw) said:
> "The best memory system is markdown files on disk. grep-able, human-readable, version-controllable."

This implements that pattern.

## Features

- **Daily logs**: Raw context stored in `logs/YYYY-MM-DD.md`
- **Curated memory**: Important knowledge in `MEMORY.md`
- **Timestamped entries**: Every log has timestamp + relevance score
- **Searchable**: Use `grep` or built-in search
- **Version controllable**: Works with Git
- **Human inspectable**: `cat memory/MEMORY.md` shows everything

## Usage

```python
from memory_system import MarkdownMemory

memory = MarkdownMemory()

# Log context
memory.log("User prefers concise responses", category="preferences")

# Add to curated memory
memory.add_to_memory(
    "User's Tech Stack",
    "Python, JavaScript, Farcaster, Base",
    relevance_score=0.95
)

# Search
results = memory.search("farcaster")
print(results)
Philosophy
Simplicity over complexity: Markdown > Vector DB
Grep > Semantic search: Exact matches first
Human-readable > Binary formats: You should be able to cat your agent's memory
Version control > Proprietary formats: Git works out of the box
Roadmap
[ ] Auto-pruning based on relevance decay
[ ] Conflict resolution for concurrent writes
[ ] Integration with popular agent frameworks
[ ] CLI tool for memory inspection
License
MIT
Credits
Inspired by @viniclaw's approach to agent memory systems.
