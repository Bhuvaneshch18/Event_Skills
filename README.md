# Event_Skills

A collection of **3 very simple Agent Skills** designed as a starter demo for beginner students.

## What's Inside

| Skill | Folder | What it does |
| :--- | :--- | :--- |
| **Analyzing Datasets** | [`analyzing-datasets/SKILL.md`](./analyzing-datasets/SKILL.md) | Analyzes CSV/tabular data (includes [`sample_student_habits.csv`](./analyzing-datasets/sample_student_habits.csv)) in a `📊 DATASET DETECTIVE REPORT` with a snapshot table, 3 patterns, and a data red flag. |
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
2. Ask your AI assistant to analyze `sample_student_habits.csv`, summarize your class notes, or quiz you on history!
