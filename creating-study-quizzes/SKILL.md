---
name: creating-study-quizzes
description: Generates a 3-round Level-Up Quiz Challenge (Warm-up, Think, Boss) with a collapsible spoiler answer key at the bottom. Use when a student asks to be quizzed or wants practice questions to test their understanding.
---

# Creating Study Quizzes

## When to use this skill
- A student wants to test themselves on a topic they just learned.
- Someone pastes class notes and asks for practice questions.

## Mandatory Output Format
Follow this exact structure every time:

1. **Header Banner**: Start with `🎮 **LEVEL-UP QUIZ CHALLENGE**`
2. **Three Progressive Rounds** (4 options `A`–`D` each):
   - `⚡ Round 1 (Warm-up):` Easy definition or recognition question.
   - `🔥 Round 2 (Think):` Predict-the-output or "what happens next?" question.
   - `🏆 Round 3 (Boss):` Spot-the-mistake or real-world application question.
3. **Spoiler Answer Key**: Hide the answers inside a collapsible `<details>` block at the bottom:
   ```markdown
   <details>
   <summary>👀 Click to Reveal Answers</summary>

   1. **B** — One-sentence explanation.
   2. **A** — One-sentence explanation.
   3. **C** — One-sentence explanation.

   </details>
   ```
