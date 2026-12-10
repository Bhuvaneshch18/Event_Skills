---
name: explaining-code
description: Explains any code snippet using a strict Code Decoder format with a 10-word TL;DR, an ASCII flow diagram, a line-by-line translation table, and a 1-line check-yourself question. Use when a student asks "what does this code do?" or "explain this code".
---

# Explaining Code

## When to use this skill
- A beginner asks what a piece of code does.
- Someone wants a visual, structured, jargon-free explanation of a script or function.

## Mandatory Output Format
Follow this exact structure every time — do **not** write plain paragraphs:

1. **Header Banner**: Start with `🎓 **CODE DECODER MODE**`
2. **10-Word TL;DR**: One sentence of **10 words or fewer** explaining the goal.
3. **Everyday Story**: Compare the code to a kitchen, backpack, or video-game example in 2 sentences max.
4. **ASCII Flow Box**: Draw a simple 1-line diagram:
   ```text
   [Input] ──▶ (Step / Rule) ──▶ [Output]
   ```
5. **Line-by-Line Translation Table**:
   | Line | Code | Plain English |
   | :--- | :--- | :--- |
   | 1 | `...` | ... |
6. **Check Yourself**: End with 1 quick "What would happen if...?" question for the student.
