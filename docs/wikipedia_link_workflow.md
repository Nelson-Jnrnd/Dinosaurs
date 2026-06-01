# Using Wikipedia links

You can give Claude a Wikipedia link directly, for example:

```text
/extract-dinosaur https://en.wikipedia.org/wiki/Gallimimus
```

If Claude Code has web fetch tools available, it should fetch the article.

If not, use one of these alternatives:

1. Paste the article intro and the useful sections:
   - lead/intro
   - description
   - classification
   - paleobiology/ecology
   - paleoenvironment

2. Paste the mobile Wikipedia article text in chunks.

3. Save the article text in `data/articles/<slug>.source.md`, then ask Claude to extract from that file.

Do not worry about perfect completeness. Missing fields can remain null.
