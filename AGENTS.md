# Agent Guidance

Treat `theme.json` and `docs/THEME.md` as the English theme contract. For Chinese-language work, use the complete localized contract and usage instructions in `docs/THEME.zh-CN.md`. Treat `src/tokens.json`, `src/tokens.css`, and `src/theme.css` as synchronized implementation assets.

- Do not activate this theme automatically from category similarity.
- Do not copy `preview/index.html` as a production page template.
- Map semantic roles to a project's approved tokens before importing theme values.
- Do not alter shared project tokens without explicit scoped authorization.
- Keep the theme version synchronized across the manifest, tokens, guide, CSS header, and changelog.
- Preserve native semantics and keyboard behavior when styling controls.
- Keep non-decorative content, selected values, placeholders, SVG affordances, and focus states inside explicit safe areas.
- Do not use Emoji decoration. Use one consistent SVG icon grammar.
- Run `python scripts/validate.py` after every structural or version change.
