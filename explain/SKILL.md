---
name: explain
description: Explains code in a clear, structured way with examples and diagrams. Use when the user wants to understand how code works.
argument-hint: [file-or-topic]
---

When explaining code, follow this structure:

## 1. Overview
Start with a one-sentence summary of what the code does.

## 2. Key Concepts
List the 2-3 most important concepts or patterns used.

## 3. How It Works
Walk through the code step-by-step. Use an ASCII diagram if it helps illustrate flow or relationships:

```
┌─────────┐     ┌─────────┐     ┌─────────┐
│  Input  │ --> │ Process │ --> │ Output  │
└─────────┘     └─────────┘     └─────────┘
```

## 4. Example Usage
Show a simple example of how to use the code.

## 5. Common Pitfalls
Mention one or two things that commonly trip people up.

---

If $ARGUMENTS is provided, focus your explanation on that specific file or topic.
Keep explanations conversational and accessible to developers of all levels.
