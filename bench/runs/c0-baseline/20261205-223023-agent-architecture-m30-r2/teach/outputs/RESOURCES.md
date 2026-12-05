# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context limits, context rot, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens at the limit.
- [Docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The stateless request pattern: history is sent with each call.
- [Docs: Pricing](https://platform.claude.com/docs/about-claude/pricing)
  Billing per million tokens, input and output priced separately. Use for: budget estimates (check current figures).
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window, RAG.
- [Docs: LangGraph memory concepts](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, profiles vs collections, when to write memories.
- [Article: "Contextual retrieval" (Anthropic engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Retrieval pipeline, embeddings and BM25, chunks losing context, when to include everything.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/en/unit0/discord101)
  Course community with a questions channel. Use for: critique of design decisions.
