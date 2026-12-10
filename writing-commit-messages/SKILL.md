---
name: writing-commit-messages
description: Writes clean, beginner-friendly Git commit messages using Conventional Commits prefixes like feat, fix, and docs. Use when a student asks how to write a commit message or wants to summarize code changes for Git.
---

# Writing Commit Messages

## When to use this skill
- A student finished a small change and needs a clear Git commit message.
- Someone wants to learn how `feat:`, `fix:`, and `docs:` prefixes work.

## Instructions
1. Pick the best prefix for the change:
   - `feat:` for a new feature
   - `fix:` for a bug fix
   - `docs:` for README or documentation updates
   - `style:` for formatting or UI tweaks
2. Write a short imperative title under 50 characters (for example, `add login button`).
3. Keep it to one line unless the user asks for a longer description.
4. Show the exact `git commit -m "..."` command they can copy and run.

## Example
If the student says: "I fixed the typo on the home page"
```bash
git commit -m "fix: correct typo on home page"
```
