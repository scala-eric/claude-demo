# Git Worktrees

Worktrees let you have multiple branches checked out simultaneously in separate directories. This is especially useful with Claude Code, since you can work on one branch while Claude works on another.

## Clone as a Bare Repo

```bash
mkdir -p ~/git/scala
git clone --bare git@github.com:scala-computing/scala.git ~/git/scala/.bare
echo "gitdir: .bare" > ~/git/scala/.git
```

## Add a Worktree

```bash
cd ~/git/scala
git worktree add main main
git worktree add my-feature origin/my-feature
```

This gives you a layout like:

```
~/git/scala/
├── .bare/
├── .git
├── main/
└── my-feature/
```

Each directory is a fully independent checkout. You can `cd` into any of them and work normally.

## Common Commands

List worktrees:

```bash
git worktree list
```

Remove a worktree when you're done with it:

```bash
git worktree remove my-feature
```
