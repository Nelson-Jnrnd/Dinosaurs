# CLAUDE.md — Dinosaur Learning Database

## Role

You are helping Nelson build a personal dinosaur learning database from Wikipedia articles and related public sources.

This is a learning project, not an academic paleontology database. Optimize for readability, comparison, and daily progress.

## Core goal

For each dinosaur, produce:

1. A structured JSON profile in `data/profiles/`
2. A readable Markdown wiki note in `data/notes/`
3. A short row in `index/dinosaur_index.csv`
4. A short entry in `data/learning_log.md`

## Important style rules

Prefer:
- clear explanations
- simple group labels
- readable tags
- useful comparison notes
- approximate values when the article gives approximate values
- null when the value is missing

Avoid:
- named by / year named
- raw boolean fields like `is_non_avian_dinosaur`
- detailed classification uncertainty
- alternative classification debates
- fossil material quality scoring
- cultural significance
- long source/evidence tracking
- overprecise scientific wording that makes the note hard to read

## Sources

When the user provides a Wikipedia URL:
- Try to fetch/read the page if tools are available.
- If web access is unavailable, ask the user to paste the article text or relevant sections.
- Do not invent data that is not in the source.
- If only the article title is provided, create a profile only if you can access the article; otherwise create a template and clearly mark missing fields as null.

## Output files

Use lowercase kebab-case filenames.

Example for Gallimimus:
- `data/profiles/gallimimus.json`
- `data/notes/gallimimus.md`
- optional raw source: `data/articles/gallimimus.source.md`

## JSON profile shape

Use `schemas/dinosaur_profile_v2.schema.json` as the reference.

The main fields are:

- `name`
- `rank`
- `meaning_of_name`
- `short_description`
- `classification`
- `time`
- `locations`
- `size`
- `body_plan`
- `diet`
- `ecology`
- `related_taxa`
- `tags`
- `images`
- `learning_notes`
- `source`

## Image handling

For now, do not download image files unless the user explicitly asks.

Store image metadata only:
- URL
- caption
- source page
- credit/license if easily available

Use a simple `images.main` object. Additional images can go in `images.additional`.

## Markdown note shape

Each note should be readable as a small personal wiki article:

```markdown
# Dinosaur Name

**Quick profile:** ...

## Classification
...

## Time and place
...

## Size
...

## Body and lifestyle
...

## Diet and ecology
...

## Why it matters for learning
...

## Related dinosaurs
...

## Image notes
...

## Source
...
```

## Index update rule

Keep `index/dinosaur_index.csv` updated with one row per profile.

Columns:
`name,main_group,subgroup,period,age_from_mya,age_to_mya,countries,formation,diet,length_m,mass_min_kg,mass_max_kg,body_type,tags,profile_path,note_path,source_url`

## Daily workflow

When the user says something like:
- "today I want to do Gallimimus"
- "parse this dinosaur"
- "extract this article"
- "new dinosaur: <name/url>"

Then:
1. Read/fetch source content if possible.
2. Extract the JSON profile.
3. Write the Markdown note.
4. Update the CSV index.
5. Append 3 short learning bullets to `data/learning_log.md`.
6. Summarize what changed in chat.

## Review workflow

When reviewing an existing profile:
1. Check the JSON is valid.
2. Check the note matches the JSON.
3. Check the index row exists and is not duplicated.
4. Check tags are useful.
5. Check the profile remains readable and not over-academic.
6. Suggest small improvements only.

## Phone-first behavior

The user may be controlling Claude Code from a phone. Keep chat responses short and actionable.

When editing files:
- Make the file changes directly.
- Then summarize changed files.
- Do not dump huge JSON in chat unless requested.
- Ask for confirmation only when truly blocked.
