# Agent Architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, compaction, note-taking, just-in-time retrieval. Use for: primary source on O3.
- [Docs: Context windows (Claude)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow, context rot. Use for: window limits.
- [Docs: Working with messages (Claude)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless API, resending history. Use for: first model calls in code.
- [Docs: Pricing (Claude)](https://platform.claude.com/docs/en/about-claude/pricing)
  Input, output and cache token billing. Use for: budget estimates; recheck current prices.
- [Docs: Glossary (Claude)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window, RAG.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, stores, when to write memories. Use for: memory design in Python.
- [Article: Introducing Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunking, embeddings, BM25, lost chunk context. Use for: searching the machine manuals.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/en/unit0/discord101)
  Course community with a questions channel. Use for: feedback on design choices.
