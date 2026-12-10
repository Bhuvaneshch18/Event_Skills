# Event_Skills

A collection of **3 very simple, non-coding Agent Skills** designed as a starter demo for beginner students.

## What's Inside

| Skill | Folder | What it does |
| :--- | :--- | :--- |
| **ELI10 Explainer** | [`eli10-explainer/SKILL.md`](./eli10-explainer/SKILL.md) | Explains any topic in `🧠 ELI10 MODE` with a 10-word TL;DR, a pizza/video-game analogy, and a 3-step story. |
| **Summarizing Notes** | [`summarizing-notes/SKILL.md`](./summarizing-notes/SKILL.md) | Turns messy class notes into a `📝 1-MINUTE CHEAT SHEET` with 3 takeaways, a memory trick, and an exam question. |
| **Creating Study Quizzes** | [`creating-study-quizzes/SKILL.md`](./creating-study-quizzes/SKILL.md) | Turns any topic or notes into a `🎮 LEVEL-UP QUIZ CHALLENGE` (`⚡ Warm-up`, `🔥 Think`, `🏆 Boss`) with hidden spoiler answers. |

## How a Skill Works

Each skill lives in its own folder with a `SKILL.md` file:

```text
skill-name/
└── SKILL.md
```

Every `SKILL.md` has two parts:
1. **YAML Frontmatter** at the top (`name` and `description`) so the AI agent knows **when** to use the skill.
2. **Markdown Instructions** below so the AI agent knows **how** to format and deliver the answer.

## Try It Yourself

1. Download or copy any skill folder into your project's skills directory (for example, `.agent/skills/` or `~/.gemini/config/skills/`).
2. Ask your AI assistant to explain black holes, summarize your class notes, or quiz you on history!
