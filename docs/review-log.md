# Review log: what the QA loop missed

Every issue the user catches **after a page passed the QA loop** (`docs/guides/content-to-page.md`, stage 6) gets one row here. The log has two jobs:

1. **Turn repeat misses into automated checks** (promotion rule below), so the loop catches more on every page.
2. **Measure it:** rows per page = issues that escaped QA. A falling count shows the checks work.

This file is a counter, not a rule home. The rule behind a fix still goes to its home (`DESIGN.md`, page note, `CLAUDE.md`); a row only links to it.

## Adding a row

Add it in the same turn the user points the issue out (stage 7, or after hand-off). One row per issue.

- **Kind:** a short slug, reused exactly so repeats can be counted: `focus-clipped`, `lone-grid-item`, `orphan`, `overflow`, `contrast`, `wrong-token`, `spacing`, `type-size`, `copy`, `claim`, `image`, `motion`, `state`, `taste`. Add a new slug only when none fits.
- **Should have caught it:** the check that should have flagged it, or "none" if no check covers it.

## Promotion rule

When a kind gets its **second** row, add an automated check in the same turn and list it under "Checks added":

| The miss is… | Add the check to |
|---|---|
| measurable in the DOM at some width (overflow, wrapping, clipping, sizes) | `tools/handoff-check.py`, browser checks |
| a colour or contrast | `tools/contrast-check.py` |
| visible in the staged files (URLs, missing files, status, `pages.json`) | `tools/git-hooks/commit-msg` |
| a judgement a reviewer can make from `DESIGN.md` | the matching dimension's `focus` in `.claude/workflows/page-review.js`, pointing to the `DESIGN.md` section (never a copy of the rule) |

If it can't be checked automatically (`taste`), make sure its rule is in its home and write "manual: <reason>" in the Done column.

## Log

| Date | Page | What the user caught | Kind | Should have caught it | Done |
|------|------|----------------------|------|----------------------|------|
| | | | | | |

## Checks added

| Date | Kind | Check | Where |
|------|------|-------|-------|
| | | | |
