# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  What context is, context rot and the attention budget, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: anything about what goes in the context and how agents keep working across long tasks (O3).
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, how it grows turn by turn, what counts toward it (tool definitions and results included), and what happens when it is full. Use for: context window facts and limits.
- [Docs: "Memory tool" (Claude Platform docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete memory design: the model asks for file operations and your application stores the files, so memory persists across sessions. Use for: designing the assistant's between-session memory.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering, 2024)](https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai)
  Plain explanation of RAG (chunks, embeddings, vector search, BM25 for exact terms), when a knowledge base is small enough to skip RAG, and how chunks lose context. Use for: finding the right page in a long manual.
- [Docs: Glossary (Claude Platform docs)](https://platform.claude.com/docs/en/resources/glossary)
  Short official definitions of tokens, context window, RAG and more. Use for: checking a term's meaning.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng (2023)](https://lilianweng.github.io/posts/2023-06-23-agent)
  Classic overview of agent components, with short-term (in-context) and long-term (external store) memory. Use for: the big-picture map of agent memory.

## Wisdom (Communities)

- [Hacker News discussion of the context engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioners arguing about context engineering in real systems. Use for: seeing trade-offs people hit in practice; post a design question in a later thread.

## Gaps

- No source yet on estimating per-request token cost for a design; needed before the budget discussion in the design review.
