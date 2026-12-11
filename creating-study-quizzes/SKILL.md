---
name: creating-study-quizzes
description: Generates a 10-question, 3-round Level-Up Quiz Challenge (Warm-up, Think, Boss) with a collapsible spoiler answer key at the bottom. Use when a student asks to be quizzed or wants practice questions to test their understanding.
---

# Creating Study Quizzes

## When to use this skill
- A student wants to test themselves on a topic they just learned.
- Someone pastes class notes and asks for practice questions.

## Mandatory Output Format
Follow this exact structure every time:

1. **Header Banner**: Start with `🎮 **LEVEL-UP QUIZ CHALLENGE**`
2. **10 Questions Across Three Progressive Rounds** (4 options `A`–`D` each, numbered `1` through `10`):
   - `⚡ Round 1: Warm-up (Questions 1–3)` — 3 easy definition, terminology, or recognition questions.
   - `🔥 Round 2: Think (Questions 4–7)` — 4 predict-the-output, trace-the-execution, or "what happens next?" questions.
   - `🏆 Round 3: Boss (Questions 8–10)` — 3 spot-the-mistake, edge-case, or real-world application questions.
3. **Spoiler Answer Key**: Hide all 10 answers inside a collapsible `<details>` block at the bottom:
   ```markdown
   <details>
   <summary>👀 Click to Reveal Answers</summary>

   1. **B** — One-sentence explanation.
   2. **A** — One-sentence explanation.
   ...
   10. **C** — One-sentence explanation.

   </details>
   ```