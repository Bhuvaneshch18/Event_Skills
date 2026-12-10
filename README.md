# Event_Skills

A collection of **3 very simple Agent Skills** designed as a starter demo for beginner students.

## What's Inside

| Skill | Folder | What it does |
| :--- | :--- | :--- |
| **Explaining Code** | [`explaining-code/SKILL.md`](./explaining-code/SKILL.md) | Explains any code snippet in plain English using a real-world analogy and a short step-by-step breakdown. |
| **Writing Commit Messages** | [`writing-commit-messages/SKILL.md`](./writing-commit-messages/SKILL.md) | Turns a short description of code changes into a clean Conventional Commit (`feat:`, `fix:`, `docs:`). |
| **Generating a README** | [`generating-readme/SKILL.md`](./generating-readme/SKILL.md) | Generates a simple, welcoming `README.md` template for any student project. |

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

1. Clone this repository:
   ```bash
   git clone https://github.com/Bhuvaneshch18/Event_Skills.git
   ```
2. Copy any skill folder into your project's skills directory (for example, `.agent/skills/` or `~/.gemini/config/skills/`).
3. Ask your AI assistant to explain a snippet of code, write a commit message, or generate a `README.md`!
