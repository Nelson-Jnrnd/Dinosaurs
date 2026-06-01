# Dinosaur Learning Database — Claude Code Starter

This project is designed for a slow, progressive dinosaur learning workflow using Claude Code.

The goal is not to build a perfect academic paleontology database. The goal is to build readable, comparable, queryable dinosaur profiles that help you learn over time.

## Recommended setup

Open this folder in your terminal and start Claude Code from the project root:

```bash
cd path/to/dinosaur-learning-database
claude
```

For phone usage with Claude Code Remote Control:

```bash
cd path/to/dinosaur-learning-database
claude --remote-control "Dinosaur Learning Database"
```

Or start normally and then run inside Claude Code:

```text
/remote-control Dinosaur Learning Database
```

## Suggested daily workflow

1. Choose one dinosaur article from Wikipedia.
2. Give Claude the Wikipedia URL or paste the article text.
3. Run:

```text
/extract-dinosaur-profile <Wikipedia URL or dinosaur name>
```

4. Claude should create or update:
   - `data/profiles/<dinosaur-slug>.json`
   - `data/notes/<dinosaur-slug>.md`
   - `index/dinosaur_index.csv`
   - `data/learning_log.md`

5. Review the result quickly on your phone.
6. Ask for one comparison or follow-up question if you want.

## Project philosophy

Prefer:
- readable summaries
- useful tags
- practical comparison fields
- simple classification
- gradual learning

Avoid:
- academic citation tracking
- naming authors and naming year
- fossil material quality
- cultural significance
- detailed classification uncertainty
- huge schemas that make the project boring

## Main files

- `CLAUDE.md` — project instructions Claude should read automatically
- `.claude/skills/` — reusable Claude Code skills
- `.claude/commands/` — compatibility slash commands
- `schemas/dinosaur_profile_v2.schema.json` — JSON profile shape
- `templates/` — profile and wiki note templates
- `docs/` — workflow guides
- `examples/` — example profile and note
- `data/` — your growing database
- `index/dinosaur_index.csv` — simple searchable overview
