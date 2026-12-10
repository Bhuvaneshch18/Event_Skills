# Event_Skills

A collection of **3 very simple Agent Skills** designed as a starter demo for beginner students.

## What's Inside

| Skill | Folder | What it does |
| :--- | :--- | :--- |
| **Explaining Code** | [`explaining-code/SKILL.md`](./explaining-code/SKILL.md) | Explains any code snippet in plain English using a real-world analogy and a short step-by-step breakdown. |
| **Fixing Bugs** | [`fixing-bugs/SKILL.md`](./fixing-bugs/SKILL.md) | Finds and fixes simple bugs in student code, explaining what went wrong and how to avoid it next time. |
| **Creating Study Quizzes** | [`creating-study-quizzes/SKILL.md`](./creating-study-quizzes/SKILL.md) | Turns any topic or class notes into a quick 3-question multiple-choice quiz with an answer key. |

## How a Skill Works

Each skill lives in its own folder with a `SKILL.md` file:

```text
skill-name/
└── SKILL.md
```

Every `SKILL.md` has two parts:
1. **YAML Frontmatter** at the top (`name` and `description`) so the AI agent knows **when** to use the skill.
2. **Markdown Instructions** below so the AI agent knows **how** to perform the task.

## Try It Yourself

1. Download or copy any skill folder into your project's skills directory (for example, `.agent/skills/` or `~/.gemini/config/skills/`).
2. Ask your AI assistant to explain a snippet of code, fix a bug, or quiz you on a topic!
