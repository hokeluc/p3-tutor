# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on what goes in the window, context rot, compaction and note-taking. Use for: context and memory decisions.
- [Docs: Understanding the context window (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official explanation of what counts toward the window. Use for: token limits and cost questions.
- [Docs: Memory tool (Claude docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory across conversations, with the application doing the storage. Use for: designing saved notes between sessions.
- [Post: Context management (Anthropic)](https://www.anthropic.com/news/context-management)
  Context editing and clearing old tool results. Use for: keeping long loops inside the window.
- [Article: Contextual Retrieval (Anthropic)](https://anthropic.com/news/contextual-retrieval)
  Why chunks lose meaning and how adding context improves retrieval. Use for: indexing the machine manuals.

## Wisdom (Communities)

- The team's own design review: use for critique of the memory and retrieval design.

## Gaps

- A beginner-level source on choosing chunk size and search method for manuals.
