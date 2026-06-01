---
name: create-comparison
description: Create a readable comparison note between two or more dinosaur profiles already in the database.
---

# Create Dinosaur Comparison

Use this skill to compare dinosaurs in the database.

## Input

The user may ask:
- "compare Tyrannosaurus and Tarbosaurus"
- "compare Hell Creek and Nemegt dinosaurs"
- "compare ornithomimosaurs"
- "which of my dinosaurs are largest?"

## Task

Read relevant profiles in `data/profiles/` and create a Markdown note in:

`data/notes/comparisons/<comparison-slug>.md`

Create the directory if needed.

## Comparison structure

```markdown
# Comparison: A vs B

## Quick answer

## Shared traits

## Key differences

## Time and place

## Size

## Body plan and lifestyle

## What this teaches
```

## Rules

- Use only available profiles unless the user asks to fetch more.
- If data is missing, say it is missing.
- Prefer learning value over completeness.
