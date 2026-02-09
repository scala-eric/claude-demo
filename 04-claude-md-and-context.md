# CLAUDE.md and Context Management

## CLAUDE.md

CLAUDE.md files are instructions that Claude reads at the start of every session. They're how you teach Claude about your project, your conventions, and your preferences.

### Where They Live

| Location | Scope | Example Use |
|----------|-------|-------------|
| `~/.claude/CLAUDE.md` | All projects for your user | Personal preferences, writing style |
| `<repo>/.claude/CLAUDE.md` | Everyone working in this repo | Build commands, architecture notes, coding standards |
| `<repo>/CLAUDE.md` | Same as above (alternate location) | Same as above |

Files are additive. Claude sees all of them, with project-level files taking precedence when there's a conflict.

### What to Put in Them

Keep it concise. CLAUDE.md is loaded into every session, so bloat costs you context. Good things to include:

- How to build, test, and lint the project
- Coding conventions (naming, error handling, patterns to follow or avoid)
- Project structure and where to find things
- Common gotchas or things Claude tends to get wrong

Bad things to include:

- Long prose explanations (link to external docs instead)
- Anything that changes frequently
- Boilerplate that Claude already knows (e.g., how Rust borrowing works)

### Example

```markdown
## Build

cargo build --workspace
cargo test --workspace

## Conventions

- Use thiserror for error types, not anyhow.
- All public functions get doc comments.
- Tests go in a tests/ directory, not inline.

## Structure

- src/api/ - HTTP handlers
- src/domain/ - Business logic
- src/infra/ - Database and external services
```

## Context Management

Claude has a finite context window. As a conversation grows, older messages get compressed or dropped. Managing this well is the difference between a productive session and one where Claude starts forgetting what it's doing.

### Start Focused

Each session should have a clear goal. "Implement the payment webhook handler" is better than a session that drifts from debugging to refactoring to writing tests for unrelated code.

### Use /compact

The `/compact` command summarizes the conversation so far and frees up context. Use it when:

- The conversation is getting long and Claude starts repeating itself or losing track
- You've finished one subtask and want to pivot to something different
- Claude tells you context is running low

You can also pass a prompt to guide the summary: `/compact focus on the auth changes we made`.

### Start Fresh When Needed

Sometimes compacting isn't enough. If the session has gone through several unrelated topics, start a new one. It's cheap and Claude picks up project context from CLAUDE.md automatically.

### Keep Claude on Track

If Claude starts drifting, be direct:

- "Stop. Let's go back to the migration script."
- "Don't touch file X, we're only working on Y."
- "That's not what I asked. I want Z."

You're not being rude. Clear corrections save time for both of you.
