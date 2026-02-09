# Subagents

Claude Code can spawn subagents to work on tasks in parallel. Each subagent gets its own context and can read files, run commands, and make edits independently.

## When to Use Subagents

Subagents shine when you have **several parallel, mostly independent tasks**. Good examples:

- Implementing the same change across multiple modules
- Writing tests for several files at once
- Researching different parts of a codebase simultaneously
- Fixing a batch of similar issues (linting, type errors, etc.)

They are less useful when tasks are sequential or tightly coupled. If step 2 depends on the output of step 1, a single Claude session is simpler and more reliable.

## How to Use Them

You don't invoke subagents directly. Instead, describe a task that naturally breaks into parallel work, and Claude will spawn subagents when it makes sense.

For example:

> Add unit tests for the User, Order, and Payment models.

Claude may spawn three subagents, one per model, and run them concurrently.

You can also be explicit:

> Do these in parallel: rename the logger in auth.py, update the config schema in settings.py, and fix the typo in README.md.

## Things to Keep in Mind

- Each subagent has its own context window. It cannot see what other subagents are doing.
- If two subagents edit the same file, you may end up with conflicts. Keep tasks scoped to separate files when possible.
- Subagents inherit your permission mode. In auto-accept mode, their edits apply without prompting.
- More subagents means more API usage. Don't force parallelism on tasks that are naturally sequential.
