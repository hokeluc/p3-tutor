# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite attention budget, context rot, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: anything about what an agent keeps in context and how it manages long tasks. Primary source for O3.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What the context window holds, how it grows turn by turn, what counts toward it, and what happens when it overflows. Use for: token limits, window sizes, cost of long context.
- [Docs: Using the Messages API (Claude docs)](https://docs.claude.com/en/docs/build-with-claude/working-with-messages)
  States that the Messages API is stateless: the program resends the full conversation on each request. Use for: what is kept between steps, and by whom.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side tool for reading and writing memory files that persist between sessions; the check-memory-first pattern; path safety. Use for: memory between sessions, notes as memory.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering, Sep 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  How RAG works (chunking, embeddings, BM25), why chunks lose context, and when a knowledge base is small enough to put in the prompt whole. Use for: finding the right page in a long manual.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng (2023)](https://lilianweng.github.io/posts/2023-06-23-agent)
  A widely cited overview of agent components, including short-term (in-context) and long-term (external store) memory. Use for: the big-picture map of memory types.

## Wisdom (Communities)

- Your senior design team's design reviews
  Use for: defending a memory and retrieval design to people who know the makerspace's real constraints.

## Gaps

- No well-moderated public community for agent design has been vetted yet.
