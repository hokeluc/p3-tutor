# Agent Architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, compaction, note-taking, just-in-time retrieval. Use for: deciding what the assistant keeps in context. Primary source for O3.
- [Memory overview (LangChain docs)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, memory types, profile vs collection. Use for: what to save between sessions.
- [Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Basic RAG, chunking, BM25, embeddings, lost context in chunks. Use for: searching the machine manuals.
- [Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts against a window and what happens when it overflows.
- [Glossary (Claude docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window and RAG.
- [Working with messages (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless requests and sending conversation history. Use for: the first code that calls a model.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Community help and general discussion about agent apps. Use for: critique of a memory or retrieval design.
