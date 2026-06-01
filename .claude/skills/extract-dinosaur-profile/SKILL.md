---
name: extract-dinosaur-profile
description: Extract a readable dinosaur JSON profile and Markdown wiki note from a Wikipedia article URL, article text, or dinosaur name.
---

# Extract Dinosaur Profile

Use this skill when the user gives a dinosaur name, Wikipedia URL, or article text and wants it added to the project.

## Input

The user may provide:
- a Wikipedia URL
- a dinosaur name
- pasted article text
- a partial note to improve

## Task

Create or update:

- `data/profiles/<slug>.json`
- `data/notes/<slug>.md`
- `index/dinosaur_index.csv`
- `data/learning_log.md`

Use `schemas/dinosaur_profile_v2.schema.json` and `templates/`.

## Extraction priorities

Extract these fields:

1. Basic identity
   - name
   - rank
   - meaning of name
   - short description

2. Simplified classification
   - main group
   - subgroup
   - family or major clade

3. Time
   - period
   - epoch or stage
   - age range in million years ago

4. Place
   - continent
   - country
   - formation
   - important region if useful

5. Size
   - length
   - height
   - mass
   - size category

6. Body plan
   - posture
   - locomotion
   - body type
   - notable features

7. Diet and ecology
   - diet
   - habitat
   - lifestyle
   - possible behaviors

8. Related taxa
   - close relatives or commonly compared dinosaurs

9. Tags
   - useful browsing tags

10. Images
   - main image URL/caption/source if easy to extract
   - do not download images unless explicitly asked

11. Learning notes
   - 3 to 6 short notes explaining why the dinosaur is useful to know

## Do not include

- naming authors
- year named
- fossil material quality
- cultural significance
- detailed evidence tracking
- academic certainty scoring
- raw boolean field `is_non_avian_dinosaur`

## Writing rules

- Prefer readable approximate phrasing.
- Use null for missing values.
- Do not invent precise numbers.
- If uncertain, use wording like "probably herbivorous" rather than a separate uncertainty system.
- Keep Markdown notes pleasant to read.

## Final response

After editing, respond with:

```text
Done: <Dinosaur Name>
Changed:
- ...
Main learning points:
- ...
```
