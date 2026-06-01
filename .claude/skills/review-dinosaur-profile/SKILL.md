---
name: review-dinosaur-profile
description: Review an existing dinosaur profile for readability, consistency, schema fit, and index/note synchronization.
---

# Review Dinosaur Profile

Use this skill to check an existing profile and improve it.

## Task

For the requested dinosaur:

1. Read `data/profiles/<slug>.json`
2. Read `data/notes/<slug>.md`
3. Check `index/dinosaur_index.csv`
4. Validate that the profile is readable and useful
5. Fix small issues directly when safe

## Checklist

Check:

- JSON is valid
- required high-level fields are present
- Markdown note matches the JSON
- index row exists
- no duplicate index row
- tags are useful
- fields are not too academic
- missing values are null, not invented
- image metadata is simple and not excessive
- learning notes are actually helpful

## Avoid

Do not expand the profile into academic research style.
Do not add citation-heavy evidence tracking.
Do not make large changes unless requested.

## Final response

Give a short summary:

```text
Reviewed: <Dinosaur Name>
Fixed:
- ...
Still missing:
- ...
Suggested next comparison:
- ...
```
