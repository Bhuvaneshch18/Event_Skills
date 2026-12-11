---
name: summarizing-notes
description: Turns class notes, articles, or multi-page study material (up to 50+ pages) into a structured Cheat Sheet with comprehensive Key Takeaways, Quick Reference tables, Memory Tricks, and Likely Exam Questions—scaling automatically by section for long notes. Use when a student pastes notes or asks "summarize this for me".
---

# Summarizing Notes

## When to use this skill
- A student shares class notes, a textbook chapter, or a long study packet and wants a thorough yet scannable summary.
- Someone is studying or cramming before a test and needs all key concepts, comparisons, and exam questions without losing important details.

## Instructions by Note Length
- **Short notes (1–3 pages or a few paragraphs):** Produce **one** `📝 **STUDY CHEAT SHEET**` using the format below with **5–8 Key Takeaways** (or more if needed to cover every distinct concept).
- **Long notes (multi-chapter or 5–50+ pages):** Group the material into its main **chapters or topics**. For **each section**, output **5–8 Key Takeaways** (covering definitions, mechanisms, pros/cons, and key numbers), a compact **Comparison Table** if the section compares multiple methods/protocols, and **1 Memory Trick**, followed by **3 Likely Exam Questions** at the end.

## Mandatory Output Format
Follow this structure every time — do **not** write a generic summary paragraph:

1. **Header Banner**: Start with `📝 **STUDY CHEAT SHEET**`
2. **Key Takeaways** *(5–8+ concise, high-signal bullet points per section; 1–2 lines each so no important details, formulas, or protocols are dropped)*
3. **Quick Comparison Table** *(include whenever the notes compare 2+ protocols, algorithms, or categories)*
4. **Memory Trick** *(per section if long)*: One catchy mnemonic, rhyme, or visual trick inside a blockquote:
   > 💡 **Memory Trick:** ...
5. **Likely Exam Questions**: **2 questions** (short notes) or **3 questions** (long notes) a teacher would probably ask on a test, each with a concise 1–2 sentence answer.