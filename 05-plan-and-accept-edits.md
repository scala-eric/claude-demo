# Planning and Accepting Edits

A typical Claude Code session has two phases: plan first, then implement.

## Permission Modes

Press **Shift+Tab** to cycle through modes:

| Mode | Indicator | What Claude Can Do |
|------|-----------|-------------------|
| Default | (none) | Prompts you before every edit or command |
| Auto-Accept | `⏵⏵ accept edits on` | File edits are applied automatically, commands still prompt |
| Plan | `⏸ plan mode on` | Read-only. Claude can explore but cannot change anything |

## Typical Workflow

### 1. Plan

Start in plan mode by pressing Shift+Tab until you see `⏸ plan mode on`. Then describe what you want to build or change.

Claude will read files, explore the codebase, and propose a plan. It may ask clarifying questions along the way. Nothing gets modified in this phase, so it's safe to let Claude dig around freely.

### 2. Review

Read through the plan. Ask follow-up questions or request changes while still in plan mode. Press Ctrl+G to open the plan in your editor for a closer look.

### 3. Implement

Once you're happy with the plan, press Shift+Tab to switch to auto-accept or default mode. Tell Claude to go ahead and implement the plan.

In **auto-accept mode**, file edits are applied without prompting. This is useful when the plan is clear and you trust the direction.

In **default mode**, Claude asks permission before each file edit. This gives you a chance to review every change as it happens.

### 4. Verify

Ask Claude to run tests, build the project, or otherwise verify the changes. Review the results and iterate if needed.

## Tips

- You can start a session directly in plan mode: `claude --permission-mode plan`
- Plan mode is great for unfamiliar codebases. Let Claude explore and explain before making changes.
- For small, well-understood changes, skip planning and go straight to auto-accept.
