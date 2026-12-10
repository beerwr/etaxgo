# Content to page: the end-to-end workflow

Adopted from the empeo repo playbook on 2026-12-10 and adapted to eTaxGo. Read it whenever a content brief arrives for a new page or a big revision, or when deciding what a commit includes. It links to the home of every rule and never restates them: design rules live in `DESIGN.md`, hand-off checks in `handoff-review.md`, images in `images-and-assets.md`, `wp/` in `wordpress-handoff.md`.

Nine stages. The four marked ◆ are **gates**: don't start the next stage until the gate passes. Say which stage you're at in each progress update.

```
1 Intake → 2 Content check ◆ → 3 Visual plan → 4 Direction agreed ◆ → 5 Build TH
→ 6 QA loop ◆ → 7 User review → 8 Save or final → 9 Hand-off to dev ◆
```

**Automated run.** Stages 1–6 run as one workflow that stops only at the human gates. It runs only when the user asks ("run the content-to-page workflow"), with:

| When | args | Stops at |
|------|------|----------|
| New brief | `{brief:"brief/<file>.html", page?, type?}` | Stage 2 if a blocking check fails (draft message in the page note), else stage 4 if a section needs a direction pick, else stage 7 |
| Revised brief | `{brief, page, revision:true}` | same |
| After picking directions | `{page, picks:{"<section #>":"<key>"}}` | stage 7 |
| Rebuild + QA only | `{page, from:"build"}` | stage 7 |

| Stage | Runs as |
|-------|---------|
| 1–2 | agent `content-checker` (`.claude/agents/content-checker.md`) |
| 3 | agent `visual-planner` (`.claude/agents/visual-planner.md`) |
| 4–5 | steps inside `.claude/workflows/content-to-page.js` |
| 6 | workflow `qa-loop` (`.claude/workflows/qa-loop.js`, also runs alone: args `"<page-folder>"`) + `page-review` |

The stage text below is the only home of each stage's rules; the agents and workflows read it and don't restate it. Change a rule here, not in them. Stages 7–9 stay manual: user review, commit only on "commit", EN and `wp/` only on the user's yes.

---

## 1 · Intake

A brief arrives as an HTML file or a Claude Artifact link (past pages came from Artifacts such as "eTaxGo Website Redesign"). **Only its content is used:** headings, body copy, section order, CTA intent, and the facts it claims. Its layout, colours, sizes, images and components are ignored; `DESIGN.md` decides those.

1. Save the source under `brief/` at the repo root, never in `website/` (deployed). For an Artifact, save the read copy as `brief/<page-folder>.html` and record the link.
2. Create or open `docs/pages/<page-folder>.md` and add an **Intake** entry: source (file or link), date, page type, and a numbered list of sections with their copy.
3. **Page type** decides what the page needs later. A page note can override any cell.

| Type | Folder | EN | `wp/` |
|------|--------|----|-------|
| Landing (home, service, benefit…) | `etaxgo-<name>` | yes | `th/` + `en/` |
| Highlight (ad landing) | `etaxgo-highlight-*` | no (both existing ones are TH only) | `th/` only |
| Free resource (lead-gen) | `etaxgo-free-resource-*` | no (decision in `etaxgo-free-resource-vat-guide.md`) | `th/` only |
| Features | `etaxgo-features-*` | yes | `th/` + `en/` |
| System (404) | `etaxgo-404` | EN only | none: `handoff/` package |

4. Put a `Status:` line at the top of the page note: `intake` → `content-check` → `design` → `review` → `final` → `handed-off`. Update it as the page moves; stage 8 and the commit hook read it.

**Pages made before this guide have no `Status:` line.** The first time one is worked on or committed, ask once "Is this page finished?" and write `Status: final` or `Status: review` into its note before going on.

---

## 2 · Content check ◆ (before any design)

Nothing is designed until the content passes. Run all five checks, then write one **Content check report** into the page note.

| # | Check | How | Blocks the page? |
|---|-------|-----|------------------|
| 1 | **Product claims** (features, how a flow works, limits, integrations, certifications, release state) | Analio connector, `ask_analio` with product eTaxGo. Batch every claim into one question asking Yes / No / Partly per claim, with the source. A long answer comes back as `status: running` with a `jobId`: read it with `get_analio_answer`, never ask again. | **Yes** for No / Partly, and for a claim Analio can't answer (unverified) |
| 2 | **Numbers and fixed wording** (prices, customer counts, ETDA and Revenue Department wording, certificate numbers) | The same figure on a built page and its note (e.g. `etaxgo-home.md`, `etaxgo-highlight-hidden-cost.md`), the EN glossary in `handoff-review.md`, or Analio. There is no key-stats list in `CLAUDE.md` yet. | **Yes** if it differs, or if no source confirms it |
| 3 | **Customer names and logos** | Every customer named or shown must be in the customer logo set already approved for the home page (`docs/pages/etaxgo-home.md`, stats section). | **Yes** for any customer outside that set, until the user confirms |
| 4 | **Spelling** (Thai and English) | Proofread every string. Thai loanwords follow the `gofive-wikipedia-transliteration` skill. Brand rules in `CLAUDE.md` (eTaxGo casing, no middle dots). | No: fix it and list it |
| 5 | **Tone and clarity** | Plain, credible, Thai-first; numbers and dates per `DESIGN.md` F4.4, terms per F4.5. | No: suggest and list it |

**If any blocking check fails:** stop. Draft a message to the content owner in Thai, one line per issue: section, the sentence as sent, what's wrong, the source, and a suggested fix. Write it in the page note under **Message to content owner (draft)**. The user sends it; Claude never does. Set `Status: content-check` and wait for the revision.

**If it passes:** spelling and tone fixes go into the build and are listed in the hand-off. Set `Status: design`.

**A revision arrives later:** diff it against the Intake entry and re-run this stage on the changed sections only. If a change alters a section's layout, not just its words, that section goes back through stage 4.

---

## 3 · Visual plan

For every section, pick a presentation mode and write it in the page note before building. Rule 6 in `CLAUDE.md` (no fake product UI) always applies; `DESIGN.md` F1.6 sets illustration and photo style.

**Run the `visual-planner` agent** with the page folder once stage 2 passes. It writes the **Visual plan** table into the page note and never edits the page. Review its table and open questions, then go to stage 4. After a revision, run it on the changed sections only.

### Where real screens come from

1. **The eTaxGo app on UAT**, `https://app.uat.etaxgo.com/`. The user keeps it signed in, in the built-in browser or Chrome. If neither is signed in, ask the user to sign in; never type a password.
2. **Analio**, product eTaxGo: `get_screen_screenshots` (real screenshots), `get_screen_facts` (fields, statuses, flow), `find_figmalo_designs` (published designs).
3. **Figma**, when the product team has already drawn the screen.

UAT can hold real-looking company names, tax IDs and amounts. Replace every one with sample data before a screen goes on the page.

### Choose the mode

| Mode | Use it when | What it must contain |
|------|-------------|----------------------|
| **Full screen** | The point is "this is the whole product", e.g. a hero | A real screen with its shell, real labels and believable sample data. Nothing half-drawn. |
| **Focused crop** | The point is one control, card or number | Only that area; cut everything not in the sentence beside it. |
| **Setting → result** (animated) | The section is about configuring something | The setting, then the screen where its effect appears (document issued, sent to the Revenue Department, emailed), as a short sequence. |
| **Custom graphic** | The real screen wouldn't explain itself (a back-end process, a legal flow) | An infographic or a `DESIGN.md` F1.6 illustration saying what happens, not how the screen looks. Say it's "added by me" (rule 11). |

Test for each section: read only the heading and the visual. If the visual doesn't prove the heading, change the mode.

### Motion

Use the `ui-animation` skill for the sequence and `DESIGN.md` F3.3 for durations, easing and reveal. Every animation has a reduced-motion path and a static fallback that still tells the story.

---

## 4 · Direction agreed ◆

Map each section to a `DESIGN.md` component (C1–C7) or a pattern already on a built page. **Sections that map need no approval:** pick it, go on to stage 5, and list the choices in the report. The gate stops only for a section with no pattern or a new layout: it needs 2–3 directions with a reference and a pass criterion (rule 12), and that section is built only after the user picks; the other sections don't wait.

- **`DESIGN.md` wins** over the brief's sizes, colours and spacing. List where the brief differed.
- **Component choice is Claude's call.** Keep the brief's content and say which component replaced what.
- **Content may be improved** (cut, merge, reword) when it makes the page clearer or more credible. List every change. Never invent product facts or numbers.
- **Decide, don't ask** on component choices, typos and small conflicts. Ask only when a call is hard to reverse or touches something outside the page.

---

## 5 · Build TH

Edit `th.html` only (rule 4). Copy the `:root` block from `tokens.css`; read the `DESIGN.md` Foundation before setting any value. Images per `images-and-assets.md`.

**A new page** also needs, in the same turn it is created:

1. Its asset folder, `website/asset/<page-folder>-page/`.
2. Its entry in `website/pages.json` (Deploy checklist in `CLAUDE.md`): `status: "review"`, a `change` line, `en: null` until EN exists. Thumbnails and `updated` are set by the GitHub Action on push; never by hand.

**An existing page:** set its `change` line in `pages.json` when a reviewer will see the change.

---

## 6 · QA loop ◆ (runs on its own until clean)

Don't show the page before this gate passes.

**First, serve the site:** the `etaxgo` config in `.claude/launch.json` (`npx serve -p 3940 website`). `contrast-check.py` and the browser checks read `http://localhost:3940`; `handoff-check.py` starts its own server.

### Fast loop: repeat after every fix, at most 3 rounds

1. `python3 tools/handoff-check.py <page-folder> --lang th --widths 1440,1024,768,640,390,320`: structure, assets, a11y basics, orphans, overflow.
2. `python3 tools/contrast-check.py <page-folder> th`: every state, including hover and gradients.
3. **States by hand** (rule 9): every control, at every width above, default, hover, selected and keyboard focus. Watch for clipped focus rings, lone items on a second row, and sideways scroll.
4. **Spelling again** on the built page: headings, body, alt text, `aria-label`, `<title>` and meta description.

### Once the fast loop is clean: the deep pass, run once

5. The `page-review` workflow. It starts many agents, so never run it every round. Before stage 7, `apply:true` (the default) is fine; its fixes then go through the fast loop once more.
6. **Brief diff:** every Intake section is on the page, or its cut is listed.
7. **Persona pass** (`critic` agent): "As the owner or accountant of a Thai SME that must issue e-Tax invoices, do I trust this, and what's missing?" Check social proof, sample data disclosed, legal and certification claims sourced, and whether the CTA matches the offer.
8. **Load pass:** page height, controls and numbers per section, the same idea told twice.

**Still failing after 3 fast rounds:** stop looping. Report what still fails, with the check, the width and a screenshot, and let the user decide. Never present a page with known errors as passed.

When everything passes, attach desktop and mobile screenshots of every section (saved under `screenshots/`, gitignored), and set `Status: review`.

---

## 7 · User review (TH)

The user reviews `th.html`. Each round of changes goes back through the fast loop for the sections it touched.

**From this stage on, the user's hand-edited values win.** Run `page-review` only with `apply:false`, and fix by hand only what doesn't touch a value the user set.

**Every issue the user catches here is a QA miss.** Log it in `docs/review-log.md` in the same turn. When a kind of miss shows up a second time, turn it into an automated check in that same turn (promotion rule in the log).

When the user says the page is done, set `Status: final`.

---

## 8 · Save or final

A commit or push happens only on the user's literal "commit" or "push" (rule 5). When it comes, read the page's `Status:` (no line yet: ask once, as in stage 1):

| Status | What happens | Ask anything? |
|--------|--------------|---------------|
| anything before `final` | **Save.** Commit `th.html`, its assets, the page note and the `pages.json` entry. No EN, no `wp/`, no full hand-off review. Message starts `WIP <page-folder>:`. Run `handoff-check --no-browser` first; report what it finds, don't block. | No |
| `final`, page type with EN | **Final.** Ask once: "Build EN and `wp/` now?" On yes: follow "EN and `wp/` build" in `handoff-review.md`, run the full review, then commit TH + EN + `wp/` together. On no: commit as a save. | Yes, one question |
| `final`, TH-only type | Same, but the question is "Build `wp/` (TH only) now?" | Yes, one question |

**Commit message.** The first line is `<Page name>: <what changed>`, as in the log:
- English, plain words, no full stop, about 72 characters.
- The languages in brackets: `(TH)` or `(TH, EN, wp)`.
- A save starts with `WIP <page-folder>:`. A notes-only commit is `<Page name> notes: …`.

Examples from the log: `Service Provider page (TH, EN, wp); wp generator keeps body-class rules`; `Hidden-cost (TH): ETDA certificate 69-021`.

**The hooks check this on every commit and push** (`tools/git-hooks/`, enable with `git config core.hooksPath tools/git-hooks`):
- `commit-msg` blocks a staged Figma asset URL. It warns, but lets the commit through, when the first line has no `<name>: ` prefix; a page has no note or no `Status:`; a save stages EN or `wp/` or doesn't start with `WIP`; a final page with EN in `pages.json` has no EN staged; a page has no `pages.json` entry; `handoff-check --no-browser` finds errors.
- `pre-push` blocks dead CSS (`tools/clean-css.py`) and debug leftovers on every page changed in the pushed commits (`handoff-review.md`, section 3).

Read the warnings before reporting the commit.

---

## 9 · Hand-off to dev ◆

The dev receives the `wp/` folder and a hand-off note in the PR. The note fills `.github/pull_request_template.md`, the only home of what the note holds. With `gh pr create`, pass the filled template as `--body-file`.

Set `Status: handed-off`.

---

## Skills and agents per stage

| Stage | Use |
|-------|-----|
| 1–2 Intake, Content check | the `content-checker` agent, Analio (`ask_analio`, `get_analio_answer`), `gofive-wikipedia-transliteration`, `website-reviewer` (spelling, once served) |
| 3 Visual plan | the `visual-planner` agent, the UAT app in a browser, Analio (`get_screen_screenshots`, `get_screen_facts`, `find_figmalo_designs`), Figma MCP, Magnific (F1.6 illustrations and stock), `ui-animation` |
| 4 Direction | `DESIGN.md` and the Design Library, `saas-page-advisor`, `design:design-critique` |
| 5 Build | `DESIGN.md`, `frontend-design` for new layouts only |
| 6 QA loop | the `qa-loop` workflow, `tools/handoff-check.py`, `tools/contrast-check.py`, the `page-review` workflow, `design:accessibility-review`, the `critic` agent |
| 7 Review | `page-review` with `apply:false`, `docs/review-log.md` |
| 8 Save or final | `tools/git-hooks/`, `tools/<page>/build_en.py`, `tools/wp-handoff.py`, `handoff-review.md` |
| 9 Hand-off | `design:design-handoff` for the spec note |
