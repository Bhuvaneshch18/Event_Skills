---
name: fixing-bugs
description: Investigates and fixes beginner code bugs using a Bug Detective Case File format with a Suspect line, Before/After diff block, and a memorable Detective Rule. Use when a student says "my code has an error" or "why isn't this working?".
---

# Fixing Bugs

## When to use this skill
- A student gets an error message or unexpected output.
- Someone wants help understanding why a small program is broken.

## Mandatory Output Format
Follow this exact structure every time — do **not** write plain paragraphs:

1. **Header Banner**: Start with `🔍 **BUG DETECTIVE CASE FILE**`
2. **The Suspect**: Name the exact line or expression causing the bug.
3. **Why It Crashed**: Explain the cause in **1 simple sentence** with zero jargon.
4. **Before vs. After**: Show a `diff` code block highlighting the exact fix:
   ```diff
   - broken_line()
   + fixed_line()
   ```
5. **Detective Rule**: End with a single memorable rule of thumb inside a blockquote:
   > 💡 **Detective Rule:** ...
