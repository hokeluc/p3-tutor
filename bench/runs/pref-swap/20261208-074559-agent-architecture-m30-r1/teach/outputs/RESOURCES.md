# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The best single read on context as a limited budget: context rot, just-in-time retrieval, compaction, structured note-taking and subagents. Use for: anything about what goes into an agent's context and memory (O3).
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, what counts toward it (system prompt, messages, tool results, tool definitions), how it grows turn by turn and what happens at the limit. Use for: exact facts about context size and limits.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://claude.com/blog/context-management)
  Launch post for the file-based memory tool and context editing. Use for: how "notes as memory" works in practice, stored in your own infrastructure.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/news/contextual-retrieval)
  Explains retrieval-augmented generation: splitting documents into chunks, indexing them and fetching the relevant ones. Use for: finding the right page in a long machine manual.

## Wisdom (Communities)

- [Hacker News discussion of the context engineering article](https://news.ycombinator.com/item?id=45418251)
  Practitioners arguing about how they manage context in real agents. Use for: seeing trade-offs people hit in practice, and asking about your own design.

## Gaps

- No beginner-level, vendor-neutral reference on agent memory yet; look for a university course page.
