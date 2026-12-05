# Agent architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, just-in-time retrieval, compaction, note-taking. Use for: context design decisions (primary source for O3).
- [Docs: Context windows (Claude)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, growth, overflow. Use for: limits and token budgeting.
- [Docs: Using the Messages API (Claude)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless requests and conversation history. Use for: the first code that calls a model.
- [Docs: Glossary (Claude)](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG. Use for: definitions.
- [Docs: Memory tool (Claude)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Model-requested, application-run memory files. Use for: saving between sessions.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory. Use for: design vocabulary.
- [Article: Contextual Retrieval (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, BM25, embeddings, adding context to chunks. Use for: manual search.

## Wisdom (Communities)

- [Hugging Face Forums](https://discuss.huggingface.co/categories)
  Has a Beginners category with agent threads; quality varies. Use for: feedback on a design.
