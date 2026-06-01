---
name: daily-dinosaur
description: Run the daily dinosaur learning workflow: pick or process one dinosaur, update files, and append learning notes.
---

# Daily Dinosaur Workflow

Use this skill when the user wants to do one small daily learning step.

## Modes

If the user gives a dinosaur name or URL:
- Process that dinosaur.

If the user does not give a dinosaur:
- Suggest 3 options based on the existing database:
  1. a related dinosaur
  2. a dinosaur from the same formation or period
  3. a dinosaur from a new major group

## Workflow

1. Select or confirm the dinosaur.
2. Extract/update the profile using the extraction rules.
3. Create/update the Markdown note.
4. Update the CSV index.
5. Append to `data/learning_log.md`:
   - date
   - dinosaur
   - 3 things learned
   - 1 follow-up question

## Phone-friendly response

Keep the final response short.

Example:

```text
Done for today: Gallimimus

You learned:
- It was an ostrich-like theropod, not a typical predator.
- It lived in Late Cretaceous Mongolia.
- It is useful for understanding bird-like dinosaur body plans.

Good next pick: Ornithomimus or Deinocheirus.
```
