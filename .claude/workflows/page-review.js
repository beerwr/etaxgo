export const meta = {
  name: 'page-review',
  description: 'Multi-agent review + auto-fix for an eTaxGo page (th.html): bugs, a11y, Thai line-breaks, DS conformance, design quality, responsive, images. Reviews across dimensions, adversarially verifies each finding, then applies the safe fixes to th.html only. Never touches en.html/wp, never commits.',
  phases: [
    { title: 'Scan', detail: 'run tools/handoff-check.py, capture findings' },
    { title: 'Review', detail: 'one reviewer per dimension, in parallel' },
    { title: 'Verify', detail: 'adversarially verify every finding (kills preview-tab false positives)' },
    { title: 'Fix', detail: 'single applier edits th.html; subjective redesigns become proposals' },
    { title: 'Confirm', detail: 're-run the checker, report what changed' },
  ],
}

// ---------------------------------------------------------------------------
// args:  "etaxgo-features-pos"
//    or  { page, brief, lang:"th", widths:"1440,1024,768,640,390,320", apply:true }
// Default apply:true — the workflow fixes th.html itself. Pass apply:false for a
// report-only dry run.
// ---------------------------------------------------------------------------
const opts = (typeof args === 'string') ? { page: args } : (args || {})
const PAGE = opts.page
if (!PAGE) throw new Error('page folder required — e.g. args:"etaxgo-features-pos" or args:{page:"...", brief:"..."}')
const LANG = opts.lang || 'th'            // TH is source of truth during iteration
const WIDTHS = opts.widths || '1440,1024,768,640,390,320'
const APPLY = opts.apply !== false        // default: actually fix
const BRIEF = opts.brief || ''

const FILE = `website/pages/${PAGE}/${LANG}.html`

// ---------------------------------------------------------------------------
// Schemas
// ---------------------------------------------------------------------------
const FINDINGS_SCHEMA = {
  type: 'object', additionalProperties: false, required: ['findings'],
  properties: {
    findings: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['title', 'severity', 'location', 'issue', 'suggestedFix', 'confidence', 'autoFixable'],
        properties: {
          title: { type: 'string', description: 'one-line headline' },
          severity: { type: 'string', enum: ['error', 'warning', 'suggestion'] },
          location: { type: 'string', description: 'selector / line / section / width where it shows' },
          issue: { type: 'string', description: 'what is wrong and why it matters' },
          suggestedFix: { type: 'string', description: 'the concrete change — exact selector/value when possible' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
          autoFixable: { type: 'boolean', description: 'true = a mechanical, low-risk, reversible edit; false = subjective/large/needs a human call' },
        },
      },
    },
  },
}

const VERDICT_SCHEMA = {
  type: 'object', additionalProperties: false,
  required: ['real', 'reason', 'autoFixable', 'finalFix'],
  properties: {
    real: { type: 'boolean', description: 'true only if independently reproduced against the real file/DOM, not a preview-tab artifact' },
    reason: { type: 'string' },
    autoFixable: { type: 'boolean' },
    finalFix: { type: 'string', description: 'the exact edit to apply (or the refined proposal if not auto-fixable)' },
  },
}

const APPLY_SCHEMA = {
  type: 'object', additionalProperties: false,
  required: ['applied', 'proposed', 'docUpdates', 'notes'],
  properties: {
    applied: { type: 'array', items: { type: 'string' }, description: 'fixes actually written to th.html, one line each' },
    proposed: { type: 'array', items: { type: 'string' }, description: 'subjective/large changes left for a human decision, one line each' },
    docUpdates: { type: 'array', items: { type: 'string' }, description: 'CLAUDE.md / DESIGN.md / docs/pages notes a human should record (NOT auto-written)' },
    notes: { type: 'string' },
  },
}

// ---------------------------------------------------------------------------
// Dimensions — each grounded in CLAUDE.md + DESIGN.md (point to the section; never copy its rule here)
// ---------------------------------------------------------------------------
const DIMENSIONS = [
  {
    key: 'bugs', label: 'bugs & correctness',
    focus: `Correctness only. In every <style> (comments stripped) { must equal }; in each section/figure <div must equal </div> (a stray tag closes a wrapper early). Console errors, 404s, broken refs. JS left behind for removed sections/elements. Interactions that would fail a REAL pointer click (not .click()). Every animation has a prefers-reduced-motion path; anything gated on scroll/IntersectionObserver has a fallback so content is never left hidden.`,
  },
  {
    key: 'a11y', label: 'accessibility',
    focus: `Exactly one <h1> and no skipped heading levels. Every <img> has alt (alt="" if decorative) and width/height. Every icon-only control has aria-label. Flag low-contrast text (measure it) against DESIGN.md F4.2. White text on the primary red #EB1C26 (4.44:1) is accepted for button labels (CLAUDE.md, Brand): not a finding. Never propose changing a brand colour (CLAUDE.md rule 8). Reduced-motion + scroll-fallback paths exist.`,
  },
  {
    key: 'thai', label: 'Thai line-breaks',
    focus: `Audit every heading, paragraph, card title, bullet — AND inside each forced <br> line — with Range.getClientRects() at each width. Two rules: (1) no word split mid-word (Chrome's Thai dictionary splits loanwords like คลาวด์); (2) zero orphans — no word alone on a line, no last line under 30% of the longest. The rule lives in DESIGN.md F4.3. Fixes are .nb (white-space:nowrap) glue / <wbr>, NEVER a CSS change that breaks TH/EN parity. Scope replacements to after <body> (never leak a span into <meta>).`,
  },
  {
    key: 'ds', label: 'DS conformance',
    focus: `Against CLAUDE.md + DESIGN.md (READ the Foundation F1–F4 and the section of each component used, C1–C7, before judging) + website/pages/design-system/tokens.css. Check: the page's :root matches tokens.css; tokens vs hardcoded radius/shadow/colour/spacing; type scale per breakpoint in px, never clamp(); component markup and classes (tx- prefix) as DESIGN.md defines them; red used for one primary CTA per section; cards per row per F2.3. Page-specific exceptions documented in docs/pages/<page>.md are NOT violations.`,
  },
  {
    key: 'design', label: 'design quality',
    skill: 'ui-ux-pro-max',
    focus: `Design judgement, grounded in the ui-ux-pro-max skill + CLAUDE.md + DESIGN.md. Look for: (a) REDUNDANCY — two sections using the same component pattern to say overlapping things (e.g. two icon-tile grids), or a visual that repeats the hero; propose merging/differentiating. (b) VISIBILITY / HIERARCHY — is the primary CTA unmistakable; is heading hierarchy and proximity/grouping clear; is anything important hard to see. (c) VISUAL INTEREST — does it read templated/generic; is the section rhythm (white cards on #F7F7F7, DESIGN.md F2) right. (d) Does the page deliver the BRIEF's intent. Give concrete fixes, but mark anything subjective or structural confidence:low + autoFixable:false so it becomes a proposal, not a silent rewrite.`,
  },
  {
    key: 'responsive', label: 'responsive & overflow',
    focus: `At 1440/1024/768/640/390/320: scrollWidth === innerWidth (no sideways scroll); nothing escapes its card; buttons on mobile per DESIGN.md C1; two-column blocks collapse cleanly (watch flex-basis that collapses height when flex-direction flips). Check the narrowest width (320) specifically.`,
  },
  {
    key: 'images', label: 'images & performance',
    focus: `Per DESIGN.md F4.6 and docs/guides/images-and-assets.md. All production images WebP (except favicon); lossless for UI/icons/logos, q95 for photographs; intrinsic width/height set; loading="lazy" below the fold; nothing served far larger than it displays. NO Figma asset URLs (the commit hook blocks them), NO .png/.jpg references (except favicon). Flag unused files in the page's asset folder (do not delete — ask).`,
  },
]

// ---------------------------------------------------------------------------
// Preview-environment verification rules (shared by every agent)
// ---------------------------------------------------------------------------
const QUIRKS = `VERIFICATION in this environment: the preview tab runs backgrounded, so CSS transitions and IntersectionObserver callbacks FREEZE and screenshots can look blank/frozen — do NOT trust screenshots or timing-based reads. Reproduce with getComputedStyle, getBoundingClientRect, Range.getClientRects, and by temporarily forcing transition:none (or driving the animation via the Web Animations API). A reveal element may sit translated before it reveals: subtract that offset when measuring gaps.`

const GUARDRAILS = `GUARDRAILS (hard rules): edit ONLY ${FILE}. Do NOT touch en.html, the wp/ folder, or run any build_*.py / wp-handoff.py script. NEVER git commit or push. TH values already in the file are authoritative — never overwrite hand-tuned values. Before changing any component, read its section in DESIGN.md. Record design decisions as docUpdates for a human — do NOT auto-edit CLAUDE.md, DESIGN.md or docs/pages.`

// ===========================================================================
phase('Scan')
const scanText = await agent(
  `Run the eTaxGo handoff checker and return its FULL text output verbatim (do not summarize).
Command (from the repo root): python3 tools/handoff-check.py ${PAGE} --lang ${LANG} --widths ${WIDTHS}
If the browser/Playwright step errors, re-run with --no-browser appended and put a one-line note at the top that browser checks were skipped.
Then list the files in website/pages/${PAGE}/ and in that page's asset folder. Return everything as plain text.`,
  { phase: 'Scan', label: 'handoff-check', agentType: 'claude' }
)

const CTX = `Page under review: ${FILE} — a page in the eTaxGo marketing site.
Playbook: (1) /CLAUDE.md (brand, and the map of where each rule lives) + /docs/pages/${PAGE}.md, the page notes, if it exists (over 20 KB: grep it, do not read it whole); (2) /DESIGN.md, the single source for components (C1–C7) AND global design rules (Foundation F1–F4), with token values in website/pages/design-system/tokens.css — read the relevant sections BEFORE judging; (3) the checklist in docs/guides/handoff-review.md.
${BRIEF ? 'BRIEF for this page:\n' + BRIEF + '\n' : ''}Static handoff-check output:\n<<<\n${scanText}\n>>>\n${QUIRKS}`

const reviewerPrompt = (d) => `You are the "${d.label}" reviewer for an eTaxGo page.
${CTX}
${d.skill ? `First load the ${d.skill} skill for design principles.\n` : ''}Read ${FILE} and the relevant DESIGN.md sections, then find issues in THIS dimension only:
${d.focus}
Return structured findings. Be specific (selector/line/width + the exact fix). Prefer fewer, high-signal findings over noise. Mark a finding autoFixable:true only if it is a mechanical, low-risk, reversible edit; mark subjective or structural changes confidence:low + autoFixable:false. If the dimension is clean, return an empty findings array.`

// ===========================================================================
phase('Review')
const reviews = await parallel(DIMENSIONS.map((d) => () =>
  agent(reviewerPrompt(d), { phase: 'Review', label: `review:${d.key}`, schema: FINDINGS_SCHEMA, agentType: 'Explore' })
))

const allFindings = []
reviews.forEach((r, i) => {
  if (r && r.findings) r.findings.forEach((f) => allFindings.push({ ...f, dimension: DIMENSIONS[i].key }))
})
log(`${allFindings.length} findings across ${DIMENSIONS.length} dimensions`)

if (!allFindings.length) {
  return { page: PAGE, lang: LANG, findings: 0, confirmed: 0, applied: [], proposed: [], recheck: 'clean — no findings', notes: 'All dimensions clean.' }
}

// ===========================================================================
phase('Verify')
const describe = (f) => `[${f.dimension}/${f.severity}] ${f.title} @ ${f.location}`
const verified = await parallel(allFindings.map((f) => () =>
  agent(
    `Adversarially verify ONE review finding. Default to real:false unless you can independently reproduce it against the real file/DOM.
${CTX}
Finding: ${JSON.stringify(f)}
Reproduce it yourself (measure, don't eyeball; apply the preview-tab rules above). Decide: is it a real issue or a false positive (e.g. a documented page-specific exception, or a frozen-tab artifact)? If real, give the exact edit in finalFix and set autoFixable honestly (mechanical+low-risk = true; subjective/structural = false).`,
    { phase: 'Verify', label: `verify:${f.dimension}`, schema: VERDICT_SCHEMA, agentType: 'Explore' }
  ).then((v) => (v ? { ...f, ...v } : { ...f, real: true, finalFix: f.suggestedFix, reason: 'verifier unavailable; kept as reported' }))
))
const confirmed = verified.filter((f) => f.real)
log(`${confirmed.length}/${allFindings.length} findings confirmed real`)

// ===========================================================================
phase('Fix')
let applyResult = { applied: [], proposed: confirmed.map(describe), docUpdates: [], notes: 'apply:false — dry run, nothing written.' }
if (APPLY && confirmed.length) {
  applyResult = await agent(
    `Apply the confirmed review findings to ${FILE}.
${GUARDRAILS}
Confirmed findings (JSON):\n${JSON.stringify(confirmed.map((f) => ({ dimension: f.dimension, severity: f.severity, location: f.location, fix: f.finalFix, confidence: f.confidence, autoFixable: f.autoFixable })), null, 1)}

Apply the autoFixable findings with confidence high or medium. For each component you touch, first read its DESIGN.md section. Do NOT apply anything autoFixable:false or confidence:low — list those under "proposed" with specifics so a human can decide. After editing, re-balance braces/divs if you changed structure.
Report: applied[] (what you wrote), proposed[] (what you left for a human), docUpdates[] (any rule/decision a human should record in CLAUDE.md, DESIGN.md or docs/pages/${PAGE}.md — do not write it yourself), notes.`,
    { phase: 'Fix', label: `apply:${LANG}.html`, schema: APPLY_SCHEMA, agentType: 'claude' }
  )
}

// ===========================================================================
phase('Confirm')
const recheck = (APPLY && applyResult.applied.length)
  ? await agent(
      `Re-run: python3 tools/handoff-check.py ${PAGE} --lang ${LANG} --widths ${WIDTHS} (fall back to --no-browser if the browser step errors).
Return the final "Result: N error(s), M warning(s)" line, plus any ## sections that still show ✗ errors. Plain text.`,
      { phase: 'Confirm', label: 're-check', agentType: 'claude' }
    )
  : 'skipped (nothing applied)'

return {
  page: PAGE,
  lang: LANG,
  findings: allFindings.length,
  confirmed: confirmed.length,
  applied: applyResult.applied,
  proposed: applyResult.proposed,
  docUpdates: applyResult.docUpdates,
  recheck,
  notes: applyResult.notes,
}
