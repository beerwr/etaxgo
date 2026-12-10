export const meta = {
  name: 'content-to-page',
  description: 'Runs docs/guides/content-to-page.md stages 1–6 for one eTaxGo page: intake + content check, visual plan, direction (auto where a DESIGN.md component or built pattern fits), build TH, QA loop. Stops only at the human gates: blocked content, sections that need a direction pick, and user review. Never builds EN/wp, never commits.',
  whenToUse: 'A content brief (HTML or Artifact link) arrived for a new page or a big revision. args: {brief:"<path>", page?, type?, revision?}. After picking directions: {page, picks:{"<section #>":"<direction>"}}.',
  phases: [
    { title: 'Intake + check', detail: 'content-checker agent: stages 1–2' },
    { title: 'Visual plan', detail: 'visual-planner agent: stage 3' },
    { title: 'Direction', detail: 'map sections to DESIGN.md components or built patterns; propose 2–3 directions only where none fits' },
    { title: 'Build', detail: 'build th.html for every decided section; asset folder, pages.json entry' },
    { title: 'QA', detail: 'qa-loop (fast) → page-review → qa-loop (fast + extras + proof)' },
  ],
}

// ---------------------------------------------------------------------------
// args, first run:      { brief: "brief/pos.html", page?: "etaxgo-features-pos", type?: "feature", revision?: false }
// args, after picking:  { page: "etaxgo-features-pos", picks: { "3": "B", "5": "A" } }
// args, rebuild + QA only: { page, from: "build" }
// ---------------------------------------------------------------------------
const opts = args || {}
const PICKS = opts.picks || null
const FROM = PICKS ? 'build' : (opts.from || 'intake')
if (FROM === 'intake' && !opts.brief) throw new Error('brief path required for a first run, e.g. args:{brief:"brief/pos.html"}')
if (FROM !== 'intake' && !opts.page) throw new Error('page folder required when resuming, e.g. args:{page:"etaxgo-features-pos", picks:{...}}')

let PAGE = opts.page || null
const report = { stagesRun: [] }

// ===========================================================================
if (FROM === 'intake') {
  phase('Intake + check')
  const check = await agent(
    `Run stages 1 and 2 for this brief.
brief: ${opts.brief}
page: ${opts.page || '(derive it)'}
type: ${opts.type || '(derive it)'}
revision: ${opts.revision ? 'true' : 'false'}`,
    {
      phase: 'Intake + check', label: 'content-checker', agentType: 'content-checker',
      schema: {
        type: 'object', additionalProperties: false,
        required: ['result', 'page', 'type', 'blocking', 'changedSections', 'summary'],
        properties: {
          result: { type: 'string', enum: ['pass', 'blocked'] },
          page: { type: 'string' },
          type: { type: 'string' },
          blocking: { type: 'array', items: { type: 'string' }, description: 'one line per blocking issue' },
          changedSections: { type: 'array', items: { type: 'string' }, description: 'revision only: section numbers that changed; empty otherwise' },
          summary: { type: 'string' },
        },
      },
    }
  )
  if (!check) throw new Error('content-checker did not return')
  PAGE = check.page
  report.stagesRun.push('1 Intake', '2 Content check')
  report.contentCheck = check
  if (check.result === 'blocked') {
    return {
      page: PAGE, stoppedAt: '2 Content check (gate)',
      waitingFor: 'The user sends the drafted Thai message to the content owner (section "Message to content owner (draft)" in the page note), then re-runs with the revised brief and revision:true.',
      blocking: check.blocking, ...report,
    }
  }

  // =========================================================================
  phase('Visual plan')
  const only = (opts.revision && check.changedSections.length) ? ` Plan only sections ${check.changedSections.join(', ')}.` : ''
  report.visualPlan = await agent(
    `Plan the visuals for page ${PAGE}.${only} Don't capture screenshots.`,
    { phase: 'Visual plan', label: 'visual-planner', agentType: 'visual-planner' }
  )
  report.stagesRun.push('3 Visual plan')
}

const NOTE = `docs/pages/${PAGE}.md`
const FILE = `website/pages/${PAGE}/th.html`

// ===========================================================================
phase('Direction')
const DIRECTION = {
  type: 'object', additionalProperties: false, required: ['sections'],
  properties: {
    sections: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['n', 'name', 'decided', 'story', 'reason', 'directions'],
        properties: {
          n: { type: 'string', description: 'section number from the Intake entry' },
          name: { type: 'string' },
          decided: { type: 'boolean', description: 'true when a DESIGN.md component or built pattern fits (or the user picked a direction)' },
          story: { type: 'string', description: 'DESIGN.md component (e.g. C3) or built pattern (page + section) used, or the picked direction' },
          reason: { type: 'string' },
          directions: {
            type: 'array', description: 'only when decided is false: 2–3 options',
            items: {
              type: 'object', additionalProperties: false, required: ['key', 'summary', 'reference', 'passCriterion'],
              properties: { key: { type: 'string' }, summary: { type: 'string' }, reference: { type: 'string' }, passCriterion: { type: 'string' } },
            },
          },
        },
      },
    },
  },
}
const dir = await agent(
  `Stage 4 (Direction) of docs/guides/content-to-page.md for page ${PAGE}; rule 12 in CLAUDE.md.
Read in ${NOTE}: Intake, Content check report, Visual plan (grep the headings, read only those ranges).
For each section, find the pattern that fits: a DESIGN.md component (grep -n '^### C' DESIGN.md, then read that section) or a section on a built page (grep the page notes in docs/pages/; never read a th.html whole).
- A pattern fits → decided:true, story = the component or page section. Follow stage 4's rules: DESIGN.md wins over the brief's sizes and colours; component choice is yours; list where the brief differed.
- Nothing fits, or it needs a new layout → decided:false and 2–3 directions, each with a real reference (a URL or an existing eTaxGo page section) and a pass criterion.
${PICKS ? `The user picked these directions (section → key): ${JSON.stringify(PICKS)}. Mark those sections decided:true with story = the picked direction, and read the earlier "## Direction" section in the page note for what each key meant.` : ''}
Write (replace in place) a "## Direction (auto)" section in ${NOTE}: one row per section with story or open directions, plus "brief differed" notes. Don't touch any other file.`,
  { phase: 'Direction', label: 'direction', schema: DIRECTION, agentType: 'claude' }
)
if (!dir) throw new Error('direction agent did not return')
const decided = dir.sections.filter((s) => s.decided)
const open = dir.sections.filter((s) => !s.decided)
report.stagesRun.push('4 Direction')
report.direction = dir.sections.map((s) => `${s.n} ${s.name}: ${s.decided ? s.story : 'needs pick'}`)
log(`${decided.length} section(s) decided, ${open.length} waiting for a pick`)

// ===========================================================================
const toBuild = PICKS ? decided.filter((s) => Object.prototype.hasOwnProperty.call(PICKS, s.n)) : decided
if (toBuild.length) {
  phase('Build')
  const build = await agent(
    `Stage 5 (Build TH) of docs/guides/content-to-page.md for page ${PAGE}.
Build these sections in ${FILE}, in Intake order${PICKS ? ' (the other decided sections are already built: leave them as they are)' : ''}: ${toBuild.map((s) => `${s.n} "${s.name}" → ${s.story}`).join('; ')}.
${open.length ? `Leave a clearly marked placeholder <section> (an HTML comment "<!-- PENDING DIRECTION: section N -->" and nothing visible) for: ${open.map((s) => s.n).join(', ')}.` : ''}
Sources: the Intake copy (with the spelling and tone fixes from the Content check report), the Visual plan, the Direction (auto) table — all in ${NOTE}.
Rules: CLAUDE.md (brand, rule 4 TH only, rule 6 no fake product UI, rule 11 list what you add). Copy the :root block from website/pages/design-system/tokens.css. Read DESIGN.md Foundation (F1–F4) and each component's section before setting any size, colour, gap or animation; never work from memory. Images per docs/guides/images-and-assets.md (WebP, Figma 3×, never a Figma URL). UAT captures only with sample data replacing real company names, tax IDs and amounts.
For a new page, in the same run: create website/asset/${PAGE}-page/ and add its entry to website/pages.json (status "review", a change line, en null). Never edit thumbVersion or updated: the GitHub Action sets them. For an existing page, update its change line in pages.json.
If the page already has content the user hand-edited, keep their values; build only the listed sections.
Never touch en.html or wp/. Never commit.
Return: what you built per section, what you added that the brief didn't ask for ("added by me"), and anything you couldn't build.`,
    { phase: 'Build', label: 'build:th', agentType: 'claude' }
  )
  report.build = build
  report.stagesRun.push('5 Build TH')

  // =========================================================================
  phase('QA')
  const qa1 = await workflow('qa-loop', { page: PAGE, pageReview: false, deepExtras: false })
  report.qa = { fast: qa1 }
  if (qa1 && qa1.passed === false) {
    return { page: PAGE, stoppedAt: '6 QA loop (fast loop failing)', waitingFor: 'The user decides on the issues that still fail.', stillFailing: qa1.stillFailing, ...report }
  }
  report.qa.pageReview = await workflow('page-review', { page: PAGE, apply: true })
  const qa2 = await workflow('qa-loop', { page: PAGE, pageReview: false, deepExtras: true, maxRounds: 1 })
  report.qa.final = qa2
  report.stagesRun.push('6 QA loop')
  if (qa2 && qa2.passed === false) {
    return { page: PAGE, stoppedAt: '6 QA loop (after page-review)', waitingFor: 'The user decides on the issues that still fail.', stillFailing: qa2.stillFailing, ...report }
  }
}

// ===========================================================================
return {
  page: PAGE,
  stoppedAt: open.length ? '4 Direction (partial)' : '7 User review',
  waitingFor: open.length
    ? `The user picks a direction for section(s) ${open.map((s) => s.n).join(', ')}; then run again with {page:"${PAGE}", picks:{...}}. The decided sections are built and QA'd.`
    : 'The user reviews th.html (stage 7). Show the QA screenshots. Nothing is committed; EN and wp/ are not built.',
  openDirections: open,
  ...report,
}
