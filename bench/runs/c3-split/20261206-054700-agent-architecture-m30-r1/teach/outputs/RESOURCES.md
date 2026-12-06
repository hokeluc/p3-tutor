# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time vs up-front retrieval, compaction, structured note-taking, sub-agents. Use for: what to keep in context, what to save outside it, and how to retrieve.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Definition of the context window, how history accumulates each turn, what counts toward it, context rot, caching. Use for: exact mechanics of the window and why long conversations cost more.
- [Post: "LLM Powered Autonomous Agents" by Lilian Weng](https://lilianweng.github.io/posts/2023-06-23-agent)
  Overview of agent components, including short-term memory (in-context) and long-term memory (external store with fast retrieval). Use for: the memory vocabulary and the vector-store idea.

## Wisdom (Communities)

No community has been vetted yet; add one once the learner wants it.

## Gaps

- A source on retrieval over long documents (chunking, embeddings) at beginner level, for the manuals use case.
