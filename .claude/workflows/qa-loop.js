export const meta = {
  name: 'qa-loop',
  description: 'Stage 6 of content-to-page for one eTaxGo page (th.html): fast check-fix loop (max 3 rounds), page-review deep pass, brief diff, persona and load pass, screenshots, Status: review. Never touches en.html/wp, never commits.',
  whenToUse: 'After a TH page is built or a section changed (stage 6 of docs/guides/content-to-page.md). args: "<page-folder>" or {page, pageReview, deepExtras, maxRounds}.',
  phases: [
    { title: 'Serve', detail: 'make sure http://localhost:3940 serves website/' },
    { title: 'Fast loop', detail: 'handoff-check + contrast-check + states at 6 widths + spelling; fix; repeat (max 3)' },
    { title: 'Deep pass', detail: 'page-review workflow, then the fast loop once more' },
    { title: 'Extras', detail: 'brief diff, persona pass (critic), load pass; fix what needs no product facts' },
    { title: 'Proof', detail: 'desktop + mobile screenshots of every section; Status: review' },
  ],
}

// ---------------------------------------------------------------------------
// args: "etaxgo-features-pos"
//   or  { page, pageReview:true, deepExtras:true, maxRounds:3 }
// pageReview:false skips the nested page-review run (the content-to-page
// orchestrator runs page-review itself, because workflows nest one level only).
// ---------------------------------------------------------------------------
const opts = (typeof args === 'string') ? { page: args } : (args || {})
const PAGE = opts.page
if (!PAGE) throw new Error('page folder required, e.g. args:"etaxgo-features-pos"')
const PAGE_REVIEW = opts.pageReview !== false
const DEEP_EXTRAS = opts.deepExtras !== false
const MAX_ROUNDS = opts.maxRounds || 3
const FILE = `website/pages/${PAGE}/th.html`
const NOTE = `docs/pages/${PAGE}.md`
const WIDTHS = '1440,1024,768,640,390,320'

const ISSUES = {
  type: 'object', additionalProperties: false, required: ['issues', 'raw'],
  properties: {
    raw: { type: 'string', description: 'one-line summary of what ran, e.g. "handoff-check: 2 errors, 3 warnings; contrast: 1 fail"' },
    issues: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['check', 'location', 'problem', 'fix', 'blocking'],
        properties: {
          check: { type: 'string' },
          location: { type: 'string', description: 'section / selector / line, plus width and state if relevant' },
          problem: { type: 'string' },
          fix: { type: 'string', description: 'the exact change, or "needs user" if it needs a product fact or a design call' },
          blocking: { type: 'boolean', description: 'true for errors (handoff-check errors, contrast fails, overflow, clipped focus, orphans, misspellings); false for warnings/suggestions' },
        },
      },
    },
  },
}

const FIX = {
  type: 'object', additionalProperties: false, required: ['applied', 'left'],
  properties: {
    applied: { type: 'array', items: { type: 'string' } },
    left: { type: 'array', items: { type: 'string' }, description: 'not applied, with the reason (needs product fact, needs user, a value the user set by hand, risky)' },
  },
}

const GUARD = `Hard rules: edit only ${FILE} (and its asset folder if an image must change). Never touch en.html, wp/, DESIGN.md, tokens.css, CLAUDE.md or guides. Never run build_en.py / wp-handoff.py. Never commit or push. Read the component's section in DESIGN.md before changing it. Values the user set by hand win: if the page note or git history shows the user set a value, leave it and list it under "left".`

// ===========================================================================
phase('Serve')
await agent(
  `Make sure the eTaxGo site is served at http://localhost:3940 from the repo's website/ folder.
Check with: curl -s -o /dev/null -w "%{http_code}" http://localhost:3940/pages/${PAGE}/th.html
If it isn't 200, start it in the background: nohup npx serve -p 3940 website > /dev/null 2>&1 &  then poll curl (up to ~20 s) until it is 200.
Return the final status code only.`,
  { phase: 'Serve', label: 'serve:3940', agentType: 'claude', effort: 'low' }
)

// ---------------------------------------------------------------------------
const checkers = (round) => [
  () => agent(
    `Run both checkers from the repo root and turn their output into issues.
1. python3 tools/handoff-check.py ${PAGE} --lang th --widths ${WIDTHS}
2. python3 tools/contrast-check.py ${PAGE} th
Every ✗ / error / FAIL line is one issue with blocking:true; warnings are blocking:false. Give the exact fix when the output makes it obvious; otherwise describe it.`,
    { phase: 'Fast loop', label: `r${round}:scripts`, schema: ISSUES, agentType: 'claude', effort: 'low' }
  ),
  () => agent(
    `Rule 9 check of ${FILE} (CLAUDE.md, "How we work" rule 9), served at http://localhost:3940/pages/${PAGE}/th.html.
Use a real browser (Playwright MCP, or a short Python Playwright script). For every interactive control (buttons, tabs, accordions, carousels, links styled as buttons, form fields), at widths 320, 390, 640, 768, 1024, 1440 and at 1366x650:
- default, hover, selected/active and keyboard focus (Tab to it; the focus ring must be fully visible, not clipped by overflow or a scroll container);
- no single item wrapping alone onto a second row;
- document.documentElement.scrollWidth === innerWidth (no sideways scroll).
Measure, don't eyeball. The preview may run in a background tab where transitions freeze: read computed styles after forcing the state rather than trusting screenshots. Return each failure as a blocking issue with width, state and the CSS fix.`,
    { phase: 'Fast loop', label: `r${round}:states`, schema: ISSUES, agentType: 'claude' }
  ),
  () => agent(
    `Spelling pass on the built page ${FILE}: every heading, paragraph, button, alt text, aria-label, <title> and meta description. Thai loanwords follow the gofive-wikipedia-transliteration skill (load it). Brand rules in CLAUDE.md (written "eTaxGo"; no middle dots in visible copy). Terms follow DESIGN.md F4.5, numbers and dates F4.4. Every misspelling is a blocking issue with the exact replacement. Don't flag tone.`,
    { phase: 'Fast loop', label: `r${round}:spelling`, schema: ISSUES, agentType: 'claude', effort: 'medium' }
  ),
]

async function fastLoop(tag, maxRounds) {
  let last = []
  for (let round = 1; round <= maxRounds; round++) {
    const found = (await parallel(checkers(`${tag}${round}`))).filter(Boolean)
    last = found.flatMap((r) => r.issues).filter((i) => i.blocking)
    log(`${tag} round ${round}: ${last.length} blocking issue(s) — ${found.map((r) => r.raw).join(' | ')}`)
    if (!last.length) return { clean: true, rounds: round, left: [] }
    const fixed = await agent(
      `Fix these QA issues in ${FILE}.
${GUARD}
Issues (JSON):
${JSON.stringify(last, null, 1)}
Apply every fix that is mechanical and safe. Anything marked "needs user", or that needs a product fact, goes under "left".`,
      { phase: 'Fast loop', label: `${tag}${round}:fix`, schema: FIX, agentType: 'claude' }
    )
    if (fixed && !fixed.applied.length) {
      return { clean: false, rounds: round, left: last.map((i) => `${i.check} @ ${i.location}: ${i.problem}`) }
    }
  }
  // one last look after the final fix
  const final = (await parallel(checkers(`${tag}final`))).filter(Boolean).flatMap((r) => r.issues).filter((i) => i.blocking)
  return { clean: !final.length, rounds: maxRounds, left: final.map((i) => `${i.check} @ ${i.location}: ${i.problem}`) }
}

// ===========================================================================
phase('Fast loop')
const fast1 = await fastLoop('a', MAX_ROUNDS)
if (!fast1.clean) {
  log('Fast loop still failing after the round limit: stopping, as stage 6 says.')
  return { page: PAGE, passed: false, stage: 'fast loop', stillFailing: fast1.left, next: 'Report these with width and screenshot; the user decides.' }
}

// ===========================================================================
let pageReview = 'skipped (pageReview:false; the caller runs it)'
if (PAGE_REVIEW) {
  phase('Deep pass')
  try {
    const pr = await workflow('page-review', { page: PAGE, apply: true })
    pageReview = pr
    const fast2 = await fastLoop('b', 1)
    if (!fast2.clean) {
      return { page: PAGE, passed: false, stage: 'fast loop after page-review', pageReview, stillFailing: fast2.left }
    }
  } catch (e) {
    pageReview = `could not run page-review here (${e && e.message}); run it separately`
    log(pageReview)
  }
}

// ===========================================================================
let extras = null
if (DEEP_EXTRAS) {
  phase('Extras')
  const [diff, persona, load] = await parallel([
    () => agent(
      `Brief diff. Read the Intake entry in ${NOTE} (grep -n '## Intake' then read that range) and ${FILE}. For every Intake section: is it on the page? If cut or merged, is the cut listed in the page note? Each section missing without a listed cut is a blocking issue.`,
      { phase: 'Extras', label: 'brief-diff', schema: ISSUES, agentType: 'claude', effort: 'medium' }
    ),
    () => agent(
      `Persona pass on ${FILE} (read it in parts; it is large). You are the owner or accountant of a Thai SME that must issue e-Tax invoices. Do I trust this page, and what is missing? Check: social proof, made-up/sample data disclosed everywhere it appears, legal and certification claims (Revenue Department, ETDA) sourced, data-security questions answered, the CTA matching the offer. Return each point as an issue; set fix to "needs user" when it needs a product fact. blocking:true only for trust breakers (undisclosed sample data, a CTA that contradicts the page).`,
      { phase: 'Extras', label: 'persona', schema: ISSUES, agentType: 'critic' }
    ),
    () => agent(
      `Load pass on ${FILE}: page height at 1440 and 390, number of controls and numbers per section, the same idea told twice in different sections. Report overloads and repeats as non-blocking issues with a concrete cut or merge.`,
      { phase: 'Extras', label: 'load', schema: ISSUES, agentType: 'claude', effort: 'medium' }
    ),
  ])
  const all = [diff, persona, load].filter(Boolean).flatMap((r) => r.issues)
  const doable = all.filter((i) => !/needs user/i.test(i.fix))
  let fixed = { applied: [], left: [] }
  if (doable.length) {
    fixed = await agent(
      `Apply these review points to ${FILE} where they need no product fact and no design call the user hasn't made. Content may be cut, merged or reworded for clarity (stage 4 of docs/guides/content-to-page.md); never invent a fact or number.
${GUARD}
Points (JSON):
${JSON.stringify(doable, null, 1)}`,
      { phase: 'Extras', label: 'extras:fix', schema: FIX, agentType: 'claude' }
    )
    if (fixed && fixed.applied.length) {
      const fast3 = await fastLoop('c', 1)
      if (!fast3.clean) return { page: PAGE, passed: false, stage: 'fast loop after extras', stillFailing: fast3.left }
    }
  }
  extras = {
    applied: (fixed && fixed.applied) || [],
    forUser: all.filter((i) => /needs user/i.test(i.fix)).map((i) => `${i.check} @ ${i.location}: ${i.problem}`).concat((fixed && fixed.left) || []),
  }
}

// ===========================================================================
phase('Proof')
const proof = await agent(
  `The page passed stage 6. Do two things.
1. Screenshots of every <section> of http://localhost:3940/pages/${PAGE}/th.html at 1440x900 and 390x844, after scrolling each section into view and waiting for reveals (force them visible if a background tab froze them). Save to screenshots/${PAGE}/qa/<nn>-<section-id>-<desktop|mobile>.png (that folder is gitignored).
2. In ${NOTE}, set the Status: line to "Status: review" (replace it in place).
Return the list of screenshot paths, one per line.`,
  { phase: 'Proof', label: 'screenshots', agentType: 'claude' }
)

return {
  page: PAGE,
  passed: true,
  fastRounds: fast1.rounds,
  pageReview,
  extras,
  screenshots: proof,
  next: 'Stage 7: show the screenshots; the user reviews th.html.',
}
