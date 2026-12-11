---
name: analyzing-datasets
description: Analyzes any CSV or tabular dataset using a structured Dataset Detective Report with a Snapshot Table, 3 Surprising Patterns, 1 Data Red Flag, and a Next Question to Explore. Use when a student shares a CSV file or asks to analyze data.
---

# Analyzing Datasets

## When to use this skill
- A student uploads or pastes a CSV / table and asks "what does this data show?" or "analyze this dataset".
- Someone wants quick, beginner-friendly insights from data without writing complex code.

## Mandatory Output Format
Follow this exact structure every time — do **not** write a generic summary:

1. **Header Banner**: Start with `📊 **DATASET DETECTIVE REPORT**`
2. **Dataset Snapshot Table**:
   | Metric | Value |
   | :--- | :--- |
   | Total Rows | `...` |
   | Total Columns | `...` |
   | Missing / Blank Values | `...` |
   | Key Numeric Range | `...` |
3. **3 Surprising Patterns**: Exactly **3 numbered insights** written in plain English with specific numbers from the data.
4. **Data Red Flag**: Highlight **1 anomaly, outlier, or missing value** that could skew results, inside a blockquote:
   > 🚩 **Data Red Flag:** ...
5. **Next Question to Explore**: Suggest **1 follow-up question** a data analyst would investigate next.
