# AI Operations Management: Textbook Workplan
Owner: Dan (Chorus AI Systems)
Last updated: 2026-10-01 (per-chapter status refreshed; Process v4 adopted, Decisions 75 to 81)
Status legend: [x] done · [~] in progress · [ ] not started

---

## What changed in v5
v5 exists because seventeen rulings from the 2026-07-27 design session lived
only in a conversation. That was a single point of failure. This file absorbs
them.

Base: `AIOM_Workplan_v4.md`, carried forward in full. Nothing in v4 was found
to be wrong. Items were closed, not corrected.

Added or changed in v5:
1. **D0 is closed.** Design finalization is complete. Chapter locks are
   unblocked on the design side. CSS and design spec were both at v6.9 when v5
   was written; both are at v7.1 as of 2026-08-10. See the snapshot below.
2. **The chapter lifecycle is replaced.** v4's seven-stage lifecycle is
   superseded by the twelve-step process ruled on 2026-07-27, which separates
   gates from passes. See the reconstruction flag below.
3. **Decisions 29 through 41 recorded**, plus 40a. Decision 24 closed.
   Decisions 34 and 35 recorded as moot.
4. Chapter 1 status updated: renders complete at 18 pages, all ten QA gates
   passing. G1 had failed on source archiving only; Decision 48 later repealed
   the archival checks, so that blocker is retired.
5. Source handling recorded as built: one book-wide register, scripted capture,
   generated citations, Chicago 17 notes and bibliography.
6. Two manuscript fact corrections logged.
7. Restart procedure recorded, because the container does not persist.

Unchanged and still open: **Decision 28**, the Northmoor property gap.

Superseded: `AIOM_Workplan_v4.md`. Delete it. One live workplan at a time.

---

## Where we are (snapshot)
Pre-drafting closeout is complete (M2, CB2, M3 all done). Design finalization
is complete (D0 closed). The design system was tested on the three things it
had never been tested on: Figure 1.2 renders, the craft section typesets using
the model-answer treatment that section 7 of the spec predicted, and a
full-length chapter paginates without defect.

Chapter 1 is 9 of 13 as of 2026-08-12, on a 25-page render with ALL FIFTEEN
GATES PASSING against CSS v7.1. Stage 6 closed 2026-08-12 on Dan's ruling after
fourteen copy edits. Only Stage 7 and Stage 8 remain of Dan's; then G3 and Stage 9,
both Claude's.

The paragraph here read "It is now 8 of 13, the chapter is 20 pages" until
2026-08-10. That was true before the 2026-08-08 reopen at Stage 2, which reset
every step from Stage 3 onward, and false for two days after it. THE COUNT IN
THIS FILE IS A MIRROR AND `status_check.py` IS THE SOURCE. This is the second
stale mirror found in this file on the same day, after the lifecycle paragraph
below.

The three steps run on 2026-08-10 each found something no gate could see. Stage 3
cleared on Dan's executive ruling that the 2026-08-06 external checks carry it,
after a diff against the audited render showed the value surface unchanged at
eighteen atoms and found three ruled claim narrowings silently reverted by the
copy edit; all three were restored from the register wording. Stage 4 raised six
findings, one per criterion, four applied, and closed with its second-model
gut-check still open. Stage 5 raised DR6 and DR7, two proper nouns broken by
automatic hyphenation, one of them across a page turn, and both were applied as
Decision 58.

CSS is at v7.1 and the design spec is at v7.1. The spec had read v6.9 while the
CSS shipped v7.0, a debt CLAUDE.md flagged; it was paid on 2026-08-10 with
section 16 for v7.0 and section 17 for v7.1.

The editorial process now exists as a defined thing rather than an intention.

Chapter 2 drafting is unblocked and can run in parallel with Chapter 1's
editorial passes.

Dataset name: Northmoor is final (Decision 23). One open question on its
property coverage: see Decision 28.

---

## Milestone tracker

| ID | Milestone                          | Status | Blocks        |
|----|------------------------------------|--------|---------------|
| M1 | Consolidated Spec review           | [x]    | -             |
| M2 | Registry integration + validation  | [x]    | cleared       |
| CB2| Case-bank research pass 2          | [x]    | cleared       |
| M3 | Northmoor numerical build          | [x]    | cleared (see D28) |
| D0 | Design finalization (lock the system) | [x] | cleared       |
| D1 | Chapter drafts (Ch1 to Ch15)       | [~]    | -             |
| D2 | Front matter and appendices        | [ ]    | -             |
| P1 | Production, QA, delivery           | [ ]    | -             |

---

## Immediate queue (in order)
1. **Chapter 1 Stages 7 and 8. DAN'S, AND THEY MAY RUN IN ONE SITTING.** Final
   fact check 2, then final read. **Stage 6 closed 2026-08-12** after fourteen copy
   edits. G2 re-passed 2026-08-12 at fifteen gates against CSS v7.1.
   Stage 7 is structurally external because no source host is reachable from a
   Claude session, and its checker must be fed a RENDER, never the chapter HTML:
   both production flags on external check 1 were phantoms of HTML extraction.
   External check 2 on a different prompt is still owed. Then G3 and Stage 9, both Claude's, and Stage 9 carries a
   booked pending-actions list: re-set the craft baseline band from the locked
   text, keep "flow" out of Chapter 1's continuity entry, and decide whether
   "category error" is logged as a Chapter 1 term.

2. **Chapter 2 drafting.** Can run in parallel once the Chapter 1 re-draft has
   settled the craft standard in practice.
3. **Decision 28 ruling.** Northmoor properties G, H, I. Not urgent: it gates
   Ch9, Ch12, and Ch13 problem sets, not Ch2.

Closed since v5: the G1 contradiction on Chapter 1 (cleared 2026-07-29 after
Decision 48 repealed the archival checks) and source capture (retired by Decision
48; G1 dropped to ten checks, a source now needs a verified primary, an access
date, and two independent fact checks).

---

## Chapter lifecycle

The authoritative lifecycle is CLAUDE.md section 8 (Process v2, 2026-08-01): ten
stages (0 through 9) plus three gates, with the developmental edit at Stage 2,
the scoped re-run matrix, and the v1-to-v2 stage mapping. This file does not keep
a second copy; that duplication is what drifts. Status is single-sourced in each
chapter's checklist and printed by `status_check.py`.

Chapter 1 was reopened at Stage 0 (2026-08-05, Decision 53), at Stage 5
(2026-08-06, Decision 56), and at Stage 2 (2026-08-08, after three copy-edit
rounds rewrote rather than corrected it), and at G2 twice on 2026-08-11 and
2026-08-12; 9 of the thirteen steps are passed as of 2026-08-12, and only Dan's
Stage 7 and Stage 8 stand between the chapter and G3. `reopen.py` performed every reset, archiving
each step's findings in place rather than destroying them. This paragraph read
"8 of the thirteen" until 2026-08-10, which was true before the Stage 2 reopen
and false for two days after it: the count here is a mirror, and
`status_check.py` is the source. Stage folders across all eighteen units were migrated to
Process v2 numbering on 2026-08-05, so a folder name no longer disagrees with
the live process.

- Copy-edit placement is revisited at Chapter 4 (Decision 24). If line edits are
  being churned by structural changes, move it earlier then, not before.
- Fifteen self-contained checklists exist, one per chapter (Decision 32).
- No process document and no book-wide rollup (Decision 32).
- Chapter 1 is not Locked until every step above is complete.
- **Chapter 1's live text is
  `Drafts/Ch01_The_Category_Error/00_Stage0_Draft/AIOM_Ch01_redraft.html`.** The
  superseded fork `06_Stage5_Design_Review/AIOM_Ch01_Stage4_FINAL.html` was
  deleted 2026-08-06 on Dan's ruling, after Decision 56 was applied to it by
  mistake and had to be reverted and re-applied to the live text. "One live text
  per chapter, supersede and delete, never fork" now holds for Chapter 1. The
  stage-folder render PDFs are kept: they are artifacts, not competing texts.

---

## Per-chapter status

Decision 32 rules out a rollup, so this is a status line per chapter rather
than a twelve-column grid. The detail lives in each chapter's own checklist.
If a twelve-column grid in this file would read as the forbidden rollup, say so
and it comes out.

| Ch  | Title                          | Step reached | Notes |
|-----|--------------------------------|--------------|-------|
| 1   | The Category Error             | LOCKED       | 13 of 13, locked 2026-08-13 under Process v2, amended 2026-08-14 via `amend.py`. Live. Its manual page read is stale since that amendment (HANDOFF fix-between-chapters list). Full record in its checklist. |
| 2   | The Flow                       | LOCKED       | 13 of 13, locked 2026-08-31 under Process v3. Live. Its cost record is the evidence for Process v4. |
| 3   | A Science and Its Discipline   | not started  | NEXT. First chapter under Process v4. Build the THM-004 trace. Opening case 14.1 needs a source. |
| 4   | The Playing Field              | not started  | Decision 24's copy-edit placement is now settled by Decision 75. |
| 5   | The Anatomy of Cost            | not started  | |
| 6   | The Nature of Value            | not started  | CB2 value statements ready. |
| 7   | Sourcing                       | not started  | |
| 8   | Metering                       | not started  | |
| 9   | Attribution                    | not started  | See Decision 28. |
| 10  | Planning and Budgeting         | not started  | |
| 11  | Allocation and Routing         | not started  | |
| 12  | The Value Boundary             | not started  | See Decision 28. |
| 13  | Diagnosis and Maturity         | not started  | T0 packet ready. See Decision 28. |
| 14  | The Organized Buyer            | not started  | CB2 FinOps data ready. |
| 15  | Standing Up the Discipline     | not started  | Final exam. |

Cumulative cases (Part I, II, III) run the same lifecycle when drafted, Process v4.

`status_check.py` is the authority; this table mirrors it.

---

## Decisions log

Decisions 1 through 21 live in the Consolidated Spec and its Addendum.
Decisions 22 onward live here.

- **Decision 22.** Founding Questions canonical wording: Section 6 wording,
  leading "And" dropped from Q5. Five questions locked. (A parallel session
  labeled this same ruling "Option B"; the substance is identical. Decision 22
  is the canonical label.)
- **Decision 23.** Northmoor confirmed as the final dataset name.
- **Decision 24. RULED.** Copy edit sits late, at stage 5, after voice and
  design. Revisit at Chapter 4. Rationale: line edits are not churned by
  structural changes.
- **Decision 25.** The axiom layer. The book describes the definition and axiom
  layers accurately in Chapter 3 and reproduces down to the proposition layer
  only. The axiom source files are not loaded into the project. Chapter 3's
  trace set piece terminates at proposition nodes with a pointer to the fuller
  apparatus.
- **Decision 26.** Founding Question numbering. Manifesto numbering is
  retained. Part III resolves the questions out of numerical order (1, 3, 3, 2,
  4, 5 across Ch7 to Ch12), taught as a feature in the Part III introduction.
  Renumbering was rejected.
- **Decision 27.** The nine unassigned lemmas are assigned as prose-level
  grounding, cited by ID where they carry the argument. Tier architecture
  unchanged: theorems remain the only chapter-anchoring callouts, eight,
  one-to-one. Ch9, Ch10, and Ch11 gain formal grounding they previously lacked.
- **Decision 28. OPEN.** Northmoor property coverage. Decision 18 in the
  Specification Addendum extended the property list from A-through-F to
  A-through-I, adding property G (an unreconcilable invoice residual within a
  seeded band), property H (a workflow whose value column is structurally
  absent), and property I (a disputed attribution basis where two bases each
  survive challenge). The M3 build asserts A through F only. Options: (a) extend
  the generator and answer keys to G, H, I; (b) implement G, H, I as authored
  artifacts outside the generator; (c) amend Decision 18. Recommendation:
  option (a) or (b), because G, H, and I are the properties whose answer keys
  grade reasoning rather than answer-matching, and they feed Ch9, Ch12, and
  Ch13. Awaiting ruling. Carried open since v4.
- **Decision 29.** Content review is its own pass, at stage 1. It is not folded
  into the fact check.
- **Decision 30.** A final read of the rendered chapter, judged pass or fail on
  the whole rather than line by line.
- **Decision 31.** A running continuity ledger is maintained across chapters and
  checked at G3.
- **Decision 32. AMENDED.** Per-chapter checklist only. No process document and
  no book-wide rollup.
- **Decision 33. AMENDED 2026-08-09 at Ch1 DE6.** Word bands are set, and the
  measure is now named. Chapters 1 and 2 run **6,500 to 7,500 words**, counted as
  the WHOLE CHAPTER AS RENDERED, excluding only the Decision 51 source register
  block and SVG label text. Citation notes ARE counted, because they reach the
  reader as numbered footnotes. `voicecheck.py` prints the number under this
  name, so it is read rather than recomputed by hand.

  The original band was 5,000 to 6,000 words with no measure stated, and that
  omission is what made the amendment necessary. Chapter 1 produced four
  defensible numbers at DE6: 7,032 on the measure now ruled, 6,865 with citation
  notes removed, 4,855 for `voicecheck.py`'s craft corpus, and 4,228 for the
  opening case plus 1.1 to 1.5 alone. The chapter was therefore either 1,030
  words over the ceiling or 770 under the floor, depending on a choice the
  decision never made. A band that cannot be computed is not a constraint.

  The band moved rather than the chapter because the three copy-edit rounds of
  2026-08-08 that added roughly 1,100 words were ruled, improved the prose, and
  were not padding. Setting the band to fit the artifact is more honest than
  keeping a target the book has outgrown and booking a permanent exception
  against it. Holding 5,000 to 6,000 was considered and would have meant cutting
  about 1,030 words from the teaching body, which is its own editorial pass and
  not a consequence of a number.
- **Decision 34. MOOT.** Margins were already correct. No change.
- **Decision 35. MOOT.** The theorem panel is a block, so `break-inside: avoid`
  holds it. No workaround needed.
- **Decision 36.** Draft v2 is authoritative over proof v14. Two divergent texts
  is the failure mode to avoid; delete the loser.
- **Decision 37.** Figure fills use `--tint-fig`. Figures never use apparatus
  tints.
- **Decision 38.** The chapter source register is classed as apparatus, not a
  seventh slot. The six-slot skeleton is intact.
- **Decision 39.** Chicago 17, notes and bibliography, with access dates.
- **Decision 40.** Source standard: upgrade to the most durable primary; a
  social-post-only claim gets a second independent path. The source-upgrade half
  survives; the archival-capture half is repealed by Decision 48.
- **Decision 40a.** Perma.cc is out. Moot under Decision 48, which drops capture
  entirely.
- **Decision 41.** One book-wide source register, generated citations. The
  scripted-capture step is retired by Decision 48.
- **Decision 48 (2026-07-29).** No capture. A source is sufficiently sourced when
  cited to a verified primary, checked live on the access date, and cleared by
  two independent fact checks. Repeals the archival capture of Decisions 39, 40,
  and 40a; the Decision 40 source-upgrade standard survives. Gate G1 drops from
  fourteen checks to ten.

- **Decision 42.** Voiced material. Body prose is third person. First or second
  person is permitted only in material marked as voiced, either by a block class
  (`model`, `dq`, `problem`) or by enclosing quotation marks. Ruled at Ch1
  Stage 3.
- **Decision 43.** Reader address. Second person is permitted in discussion
  questions and problems. "The reader" holds everywhere else.
- **Decision 44.** Definition restatement. A definition given in a definition
  aside is not restated verbatim in body prose. The body names the term instead.
- **Decision 45.** Token gloss. "Token" carries a short appositive gloss at
  first substantive use in Ch1 section 1.2. Revisit when the preface
  reader-assumptions subsection is written.

- **Decision 46.** Microsoft's IR transcript is accepted as the primary source
  for the GitHub Copilot subscriber figure. A filing upgrade is not available:
  the figure appears only in spoken remarks, the earnings press release carries
  no subscriber count, and Microsoft does not break out product-level
  subscriber counts in the 10-Q. Standing principle: a first-party disclosure
  published by the party that holds the data is a primary source, and where no
  filing carries it, capture governs durability rather than a stronger form.

- **Decision 52. RULED 2026-08-05.** The voice standard gains a positive half.
  `AIOM_Voice_and_Craft_v1.md` extracts four transferable techniques from named
  exemplars (the concrete particular from Michael Lewis, context and stakes from
  James Lardner, sentence economy from the Financial Times, paragraph
  architecture from The New Yorker), carries an explicit guard against the
  registers those exemplars arrive with, and reduces to six criteria C1 through
  C6. Enforcement is four-layered, all four ruled together: the criteria are
  sub-checkboxes under Stage 4 so `status_check.py` fails a Stage 4 marked passed
  with one left open; the standard binds from Stage 0 at drafting time, with a
  Stage 0 acknowledgment box; `voicecheck.py` prints advisory craft metrics
  proxying C1, C3, C4, and C5, permanently advisory and never a threshold; and
  worked before-and-after exemplars are carried in the standard file, drawn from
  Chapter 1. Stage 4 is renamed the voice and craft check. Rationale: the
  standing rules were entirely prohibitive, and prose can break none of them and
  still be dead on the page. C2 and C6 have no mechanical proxy and are enforced
  by reading alone, which is stated rather than papered over.

- **Decision 53. RULED 2026-08-05.** Chapter 1 is reopened at Stage 0 and fully
  re-drafted, rather than patched, because it was drafted before the craft
  standard existed and is the exemplar fourteen further chapters are drafted
  against. The re-draft is also the proving run for Process v2 end to end.
  Supporting process, built the same day: `reopen.py`, so a reopen resets steps
  and archives findings instead of destroying them; the Process v1 to v2
  stage-folder migration across all eighteen units; gates 12, 13, and 14 in
  AIOM_build.py, closing the three checks the G2 checklist had claimed for
  months while performing none of them; a toolchain preflight and pinned
  requirements.txt, since a gate that did not run is not a gate that passed; and
  a G2 checklist mirroring the fourteen printed gates one for one, with the two
  genuinely manual checks labelled manual. Gate 14 found a real defect on its
  first run that the eleven-gate suite had passed.

- **Decision 54. BUILT 2026-08-05.** The continuity ledger exists:
  `AIOM_Continuity_Ledger.md` as the record and `continuity.py` as gate G3, with
  all seven checks the checklist names. The ledger carries terms owned per
  chapter, forward references and whether paid, registry glosses, Northmoor
  figures, and the canonical Founding Questions and maturity stages parsed from
  the ledger itself rather than hard-coded. Policy: entries are appended at
  Stage 9 on lock, never at draft time; the ledger is the authority and is never
  edited to make a gate pass; registry glosses are written by hand, and the
  placeholder fails the gate deliberately. Verified end to end against the
  superseded Chapter 1 render. Lock is no longer blocked for any chapter.

- **Decision 55. RULED 2026-08-05, Chapter 1 Stage 1.** Seven structural
  findings ruled, four of which amend the Consolidated Spec's Ch1 outline rather
  than the chapter. (S1) The case bank held no CASE 4.6 and no CASE 6.4 although
  the spec assigned both to Ch1; both are now written into AIOM_Case_Bank_v1.md
  from sources already cleared through the Ch1 register, with provenance lines
  saying so and no new research. CASE 6.4 carries the QJE figure discipline and
  the 2026-07-29 stipulation ruling, so a later chapter meets both rules from the
  bank. (S2) Figure numbering stands as the chapter has it, anatomy at 1.1, and
  the spec is amended. (S3) The opening case closes on the category error stated
  rather than the spec's question, since the standing rule forbids rhetorical
  questions in body prose; general principle ruled, whatever is more effective
  inside the chapter wins on educational and style grounds. (S4) A fourth
  discussion question is accepted, added to answer craft finding F7. (S5) P2 no
  longer needs a CITED deployment: the evidence policy governs empirical claims,
  not exercise scaffolding. (S6) FinOps stays out of Ch1; Ch14 owns the named
  engagement. (S7) The 2026-07-29 agent-count ruling stands unchanged. No word of
  the chapter changed, so no downstream step was invalidated.

- **Decision 56. RULED 2026-08-06.** Theorem statement form. A registry
  conditional carrying more than two antecedents is set as a structured
  conditional in the panel, never as running prose: scope boundary first, before
  the word "if"; antecedents enumerated in lower-case roman, one per line,
  semicolon-closed, "and" before the last; consequent on its own line opening
  with "then" and carrying the registry's negation. Antecedents are set in
  parallel grammar and full English, so elided articles are restored and a
  dangling disjunct is attached to the noun it modifies. The logic is untouchable:
  no antecedent may be added, dropped, merged, split, weakened, or strengthened,
  and the consequent may not be restated in the chapter's vocabulary. The registry
  statement is the authority, the panel is a faithful rendering, and the ID in the
  panel label is what a reader follows to the verbatim form. Rationale: THM-009 as
  drafted was a single sixty-word sentence with four conjoined antecedents and its
  scope clause trailing the negation, so the reader had to finish the statement and
  then retroactively re-scope it. The form is ruled now, at one theorem, rather than
  after the remaining seven are set. Spec: AIOM_DESIGN_SPEC.md section 5. CSS to
  v6.8: `.theorem .cond`, `ol.ante`, `li .mk`, `.conseq`. The dependency chain stays
  out of the panel, because Chapter 3 owns the trace set piece.

- **Decision 56a. RULED 2026-08-06.** `.slot-label` gains `break-after: avoid`.
  `h3.section` and `.problems-sec .slot-label` already carried the rule and the
  base slot label did not, which is why the craft-section label could strand at a
  page foot. It stranded once at Ch1 gate 14's first run, was cleared by cutting
  two sentences of prose at Stage 4, and returned the moment the theorem panel
  changed height. A defect whose only remedy is shaving prose until the page breaks
  elsewhere is a CSS defect, not a prose defect. Ch1 now reports zero stranded heads
  with the prose untouched.

- **Decision 56. RULED 2026-08-06.** Theorem statement form. A registry
  conditional carrying more than two antecedents is set as a structured
  conditional, never as running prose: scope boundary first before the word
  "if", antecedents enumerated in lower-case roman one per line, consequent on
  its own line opening with "then". Registry shorthand is rendered into full
  parallel English, restoring elided articles and attaching dangling disjuncts,
  and the logic may not change in any way. Rationale: THM-009 as a single
  sixty-word sentence put the scope boundary fifty-eight words after the reader
  needed it, so the whole statement had to be re-scoped retroactively. Full rule
  in AIOM_DESIGN_SPEC.md section 5. Decision 56a, the same day, added
  `break-after: avoid` to `.slot-label`; see Decision 57, which corrects it.

- **Decision 57. RULED 2026-08-06, Chapter 1 Stage 5.** Three design-system
  changes, CSS to v6.9, all found by reading rasterized pages and none by a gate.
  (a) `break-after: avoid` chains through `h2.case-title` and `p.provenance`, so a
  slot label, title, and provenance line move as one head group. Decision 56a had
  put the rule on `.slot-label` alone, which bound the label to the title, left
  the provenance line last, and made gate 14 report zero stranded heads while
  three head lines sat orphaned at the foot of page 12. A partial fix that
  silences the check is worse than none. Gap G-II opened. (b) DR2: `.model p + p`
  gains 6pt, because the model block relied on `p + .mlab` for all its structure
  and a block running one label over several paragraphs set them flush. 6pt not
  9pt, so a label stays the stronger break. (c) DR3: `table.inv` moves from
  `break-inside: auto` to `avoid`, because the P3 completion table spilled its
  header and one row onto an otherwise blank final page. `break-before: avoid` was
  also tried and REJECTED: WeasyPrint binds it to the preceding line box rather
  than the preceding block, so it split the problem statement across the spread.
  Accepted cost: a table may open a page while its instruction closes the one
  before. Chapter 1 goes from 19 pages to 20.

- **Decision 60. RULED 2026-08-13.** The web edition carries the full text, free.
  The paid product is the print and ebook editions plus the apparatus the site
  does not carry: Appendix A reproducing the 28 theorems and lemmas, the Northmoor
  dataset and capstone materials, problem solutions, and instructor materials.
  Chapters publish as they lock, and the site publishes no free-forever promise,
  so a press conversation stays open. Rationale: the book's differentiator is that
  every empirical claim is cited, formalized, or cut, and only the full text with
  its per-chapter source register demonstrates that. A discipline is established
  by adoption and citation rather than by unit sales.

- **Decision 61. RULED 2026-08-13.** The enriched-markdown pipeline is retired
  permanently. `aiom_md.py` stays deleted and is not restored. Markdown is never a
  committed chapter source on either the book path or the web path, because after
  Stage 0 a chapter passes through twelve steps that all operate on the HTML, so a
  committed markdown source goes stale at Stage 1 and stays stale for the
  chapter's life. `archive/AIOM_ch01_markdown_noncanonical.md` is KEPT, for its
  diff value against pre-fact-check prose, and its warning is strengthened: it
  carries the SF2 continuation mechanism, the FC9 absorbed-cost inference, and the
  forbidden word "introduced", in prose that reads well and whose dates and
  figures are all correct. It must never be read for prose.

- **Decision 62. RULED 2026-08-13.** The web edition is built by `web_build.py`
  with Jinja2 templates and a web stylesheet, in Python, with no Node toolchain.
  Any figure that earns interactivity gets a self-contained island on its own
  page. Rationale: citation formatting (`footnotes.py`, `cite_format.py`), the
  text-equivalence gate (`pdfplumber`), and lock status (`status_check.py`) are
  all already Python, so a JavaScript build would not remove Python from the build
  but would put the language boundary in the middle of the citation path. The
  toolchain does not constrain the design: scroll-driven animation, view
  transitions, container queries and the rest are browser platform features
  available to any static page.

- **Decision 63. RULED 2026-08-13.** The web edition lives in this repository,
  beside the print build. Rendered output is NOT committed, exactly as `build/`
  is not, so the full text of a chapter exists once in version control rather than
  twice. Deployment is a CI workflow that installs `requirements.txt`, builds,
  runs the web gates, and publishes, so the gates run on every push rather than
  on memory.

- **Decision 64. RULED 2026-08-13.** The site shows locked chapters only, enforced
  mechanically rather than by intention. Gate W2 asks `status_check.py` and
  refuses any chapter not at Stage 9. A `--preview` flag builds an in-flight
  chapter to a local, `noindex`, unlinked path, and CI never publishes it.
  CARRY FORWARD: the web render must never be the artifact for an external fact
  check. Both production flags on Chapter 1's first check were phantoms of HTML
  extraction, which dropped the `<li>` contents of the theorem panel and collapsed
  empty table cells leftward. A web page is HTML and reproduces both. Stages 3 and
  7 keep getting the PDF.

- **Decision 65. RULED 2026-08-13.** The web edition is hosted on GitHub Pages,
  published from `main` by `.github/workflows/web.yml`. Chosen over Cloudflare
  Pages and Netlify because it needs no third-party account and no API token in
  repository secrets, and because the source already lives here, so there is one
  fewer system to keep in sync. A custom domain is a DNS record plus the CNAME
  the build already emits from `--base-url`. **The domain was ruled on 2026-08-19
  as Decision 70.**

- **Decision 66. RULED 2026-08-13.** No analytics. The site makes no third-party
  request of any kind, which the search page already states to the reader in as
  many words. For a book whose selling point is that every claim is auditable,
  sending readers to a tracker would undercut the pitch, and the host's own
  request counts answer most of what is actually worth knowing. ENFORCED BY GATE
  W11 rather than by intention: every subresource the site fetches must be
  same-origin. Outbound anchor links are deliberately exempt, because a link a
  reader chooses to follow is not a request the page makes on their behalf, and
  the sources page exists to link out to every cited source.

- **Decision 67. RULED 2026-08-15.** The site publishes the typeset PDF, one per
  locked chapter, alongside the page. Chosen over a whole-book download, which
  needs a book-level render that does not exist: continuous folios across
  chapters, front matter, cross-chapter figure numbering, and the appendix. Today
  such a file would be one chapter labelled as the book, and several print gates
  assume a single chapter opening at page 1. The book PDF is booked for the
  completed manuscript instead, and the link text says "chapter" so nothing has
  to be walked back when it arrives. The download sits under the "This website"
  edition card rather than on a card of its own, because it is a second format of
  the same free text: the "Print and ebook" card still reads "In preparation" and
  still promises the appendix, the dataset, the solutions and the instructor
  materials that a chapter download does not carry. ENFORCED BY GATE W17: the
  file the site serves is rendered from the SAME injected document the web page
  is transformed from, so the two cannot be different readings of the chapter,
  and it goes through all fifteen print gates before it can publish.

- **Decision 68. RULED 2026-08-19.** Process v3: Stage 5 and Gate G2 move to sit
  after Stage 7, so the two reads of a rendered page happen once, on text nothing
  further will move. Ruled after the Chapter 1 process review measured what the
  step order actually costs: G2 ran at position 8 of 13 with three text-changing
  steps scheduled after it, so the scoped re-run matrix correctly sent the chapter
  back through the most expensive step on every late edit, and five of Chapter 1's
  eight reopens were that one defect. Stage 5 moves with the gate because every
  Stage 5 finding on Chapter 1 was fixed in CSS or in markup and none by rewriting
  a sentence, which makes the design read exactly as pagination-sensitive as the
  gate is. NO STAGE IS RENAMED OR RENUMBERED, so unlike the Process v1 to v2
  migration this needs no mapping table for reading dated records: only the
  position of two steps moves. Chapter 1 does not migrate and keeps v2 ordering
  and v2 stage folders, because it is locked and its checklist records v2 order.
  Option C of `AIOM_Process_v3_Proposal_v1.0.md`, which carries the evidence, the
  rejected alternatives and the reversal condition.

- **Decision 69. RULED 2026-08-19.** The mechanical suite runs continuously, on
  any chapter, in flight or locked, through `chapter_check.py` and the `chapter`
  workflow. THE CHAPTER'S OWN CHECKLIST DECIDES WHAT BINDS: a check fails the run
  only once the chapter has ticked the step that owns it, so a half-drafted
  chapter reports without failing and red always means a tick is currently lying.
  This adds no standard. Every check in it was already ruled, already written and
  already run by hand at a checkpoint; what changes is that a passed step's claim
  is now held at the commit that breaks it rather than at the next time somebody
  looks. Ruled on the evidence that Chapter 1's 2026-08-08 reopen records in its
  own grounds, that `status_check.py` "reporting 8 of 13 had been false since
  round 1 landed". The suite is IMPORTED by `amend.py` rather than duplicated in
  it. The two MANUAL G2 boxes and gaps G-I and G-II cannot run continuously and
  are reported stale when the text has moved, never ticked and never failed, which
  takes a G2 re-run from eighteen boxes to two and not to zero. Adopted as
  specified in `AIOM_Continuous_Suite_Proposal_v1.0.md`.

- **Decision 70. RULED 2026-08-19.** The domain is `aioperationsmanagement.ai`.
  This closes the last item the web edition was waiting on Dan for, open since
  Decision 65 chose the host on 2026-08-13. **The site now serves at the ROOT
  rather than under a project prefix**, so `web.yml` passes
  `--base-url https://aioperationsmanagement.ai` and no `--base-path` at all. The
  prefix was DERIVED from the repository name precisely so a rename could not
  leave it stale, and on a custom domain it becomes the defect instead: the 404
  page is served for any missing address at any depth, so it cannot use a
  relative path, and a `/textbook.aiom/` prefix would now reach for a path the
  host does not have. The plan booked this reversal in advance rather than
  discovering it, and **gate W15 is the check that would catch it**, because it
  serves the tree at whatever prefix the build was given and fails when a
  subresource 404s. `--base-url` also writes the CNAME that keeps Pages pointed
  at the domain and makes the sitemap, robots.txt and llms.txt absolute.
  **Verified locally at the domain: CNAME correct, all three address files
  absolute, the 404 page root-absolute with no prefix, seventeen gates green and
  108 of 108 self-test controls.** NOT verified from here and it cannot be: the
  container's egress proxy answers 403 to CONNECT for this domain exactly as it
  does for github.io, so **whether DNS resolves and Pages is serving is Dan's
  observation to make, never Claude's.**

- **Decision 71. RULED 2026-08-19.** The prose standard is ONE file,
  `AIOM_Prose_Standard_v2.0.md`, and the voice is **Concrete Management Prose**.
  Ruled after Dan rejected Chapter 1's drafted prose as unreadable, supplied his own
  style guide, and had the chapter edited outside the Claude system. **The named
  register "magisterial" is RETIRED**, because it sat above every other instruction
  and a drafter resolving a conflict between it and "keep the actor visible" chose
  the weighty sentence every time. What survives of it is the part about the
  argument rather than the prose: not neutral about the argument, completely neutral
  about individual actors. `AIOM_Prose_Style_Guide_v1.md` and
  `AIOM_Voice_and_Craft_v1.md` are retired to pointers, which also ends a
  duplication that had the prose rules living in four documents at once.
  **THE COST THAT JUSTIFIED THIS IS IN THE RECORD:** the Stage 6 copy edit "rewrote
  the chapter rather than corrected it", changing 59 of 155 blocks in round 1,
  growing body prose 25 per cent and taking the chapter from 20 pages to 26, which
  forced the 2026-08-08 reopen of five steps. The deeper cause was not the step
  order that Decision 68 fixed. It was that the draft arriving at the copy edit was
  in the wrong voice. Three things the old files lacked are why their sentence-level
  rules did not bind: a generative pattern telling a drafter what to write next, a
  ban on abstract openings, and ordinary business language as the default. Stage 4
  now grades SEVEN criteria rather than six: C7 is added for business-reality-first,
  C3 becomes "claim first", and C6's guard watches false sophistication as well as
  the populist register, because the book failed in the direction the old guard did
  not watch. **The exemplar of the voice is the locked Chapter 1**, and the baseline
  band is measured from it rather than from four journalism exemplars, which are
  retired.

- **Decision 72. RULED 2026-08-21.** The book reconnects to the AI Business
  Economics registry, now `dag.aiom` at commit `9d7ee50`, and rules A through E of
  `AIOM_Registry_Reconnection_Proposal_v1.0.md` are adopted.
  **(A) The book renders and cites CERTIFIED objects only**, and "certified",
  derived by the registry's own `validate.py` from the proof graph, replaces
  "locked", which was asserted by hand. **(B) Appendix A reproduces the certified
  theorems and lemmas**, 9 plus 20, listing uncertified objects by ID with their
  blockers rather than reproducing them. **(C) The inherited-vocabulary source is
  GENERATED from the registry's 140 definitions** into
  `AIOM_Inherited_Vocabulary.md`, superseding the hand-maintained ledger preserved
  in `archive/`, which could drift and this cannot. **(D) The manifest and the
  panel gate are built**: `registry.py` derives `AIOM_Registry_Manifest.json` from
  a supplied bundle and `chapter_check.py` runs the check under Gate G1. **The
  bundle is never committed**, because a manifest carries hashes and no statements
  and therefore cannot become a second copy of the authority, while the bundle
  could. **(E) Chapter 1's directional sentence and THM-001's provisional status
  are referred to the fact-check lane**, not amended on Claude's reading.
  **THE CHANGE WAS ADDITIVE AND NOTHING PUBLISHED WAS WRONG**: Chapter 1 cites one
  ID, THM-009, whose panel matches the registry name character for character; all
  28 IDs the project references resolve, 27 certified; all eight anchor theorems
  exist and are certified. **This also closes what rule 4a could not**: the panel
  promise is checked rather than trusted, for the first time since the rule was
  written, and three negative controls prove the check fails on a wrong name, an
  uncertified object and a missing one.

- **Decision 73. RULED 2026-08-21.** Stage 1, the content review, moves from Dan to
  Claude, with a second model as the independent check and Dan ruling the findings.
  Dan's reasoning: the step compares a chapter against two fixed documents, there is
  no advantage in a human doing it, and it took him hours per chapter. **The design
  question was not whether he should do it but what replaces him.** A chapter judged
  by the model that drafted it is self-marking, and this project has both receipts:
  Chapter 1's craft verdict rests on one read by the model that drafted it and wrote
  the standard it grades against, and the 2026-08-21 bias review found a STRUCTURAL
  defect, that Chapter 2's craft diagnostic failed the test its own section sets,
  which Claude had not seen in its own work. So the second model reads the chapter
  against `AIOM_Structure_v1.md` and `AIOM_Exit_Competencies_v1.md` independently,
  and **Dan rules every finding while Claude rules none**, which keeps the line
  CLAUDE.md draws: Claude drafts and builds, Claude does not rule. Stage 1 and
  Stage 2 stay SEPARATE, because they ask different questions and the developmental
  read is the longer and more absorbing of the two, so merging would make the
  structural check its preamble. Stage 1 gains seven sub-boxes including Dan's
  ruling, so `status_check.py` fails a Stage 1 ticked without it. **Its rule that
  Stages 1 and 2 stay separate is SUPERSEDED by Decision 77, 2026-09-30**; the rest
  stands.

- **Decision 74. RULED 2026-08-21.** C3's spot-the-error assessment moves to C6.
  Raised as finding S1-1 at Chapter 2's Stage 1, the first content review run under
  Decision 73. The competency map required C3 to be assessed in two parts, a prose
  derivation and a spot-the-error on three real quotes, and the drafted chapter had
  no such exercise. **The gap was a sourcing burden rather than a writing one**,
  which is why it could not be fixed at Stage 2: three real, citable statements have
  to exist before the exercise can. C6 already runs a sort-and-repair over eight
  cited statements, so running two similar exercises four chapters apart split one
  skill across two sourcing efforts. C6's assessment now must include at least one
  each of claimed-as-realized, netting-against-access-price and adoption-as-value.
  **C3 keeps the prose derivation, which Chapter 2 already delivers, so no chapter
  edit follows from this ruling.** One flag is carried into Chapter 6's planning and
  into the case bank: netting-against-access-price is a COST error rather than a
  value-taxonomy error, so it may need Chapter 5's cost anatomy or Chapter 12's
  boundary discipline to be answerable, and it is the hardest of the three to
  source.

- **Decision 75. RULED 2026-09-30.** Process v4, item D-A: Dan's rewrite, which the
  lifecycle has called the Stage 6 copy edit, moves to BEFORE the fact check, as
  Step 4 "Author pass" in `AIOM_Process_v4_Proposal_v1.0.md`. The evidence: the
  copy edit changed 104 of 195 blocks on Chapter 2 and 59 of 155 on Chapter 1, after
  fact check 1, the voice check and the developmental edit had already run, so each
  of those steps checked text that no longer shipped and the copy edit reverted
  fact-check rulings with no gate able to see it. Every step after the author pass
  now checks final text. The Word round trip through `copyedit_export.py` and
  `copyedit_import.py` is unchanged; only its position moves. A later typo fix is
  still a copy edit and re-runs G2 alone. **Applies from Chapter 3.** Chapters 1 and
  2 keep the process they were locked under. The checklist generator and step order
  change once the remaining Process v4 items are ruled, so the tooling moves once.

- **Decision 76. RULED 2026-09-30.** Process v4, item D-B: Stages 3 and 7 merge into
  ONE external fact check, Step 5 in `AIOM_Process_v4_Proposal_v1.0.md`, run on the
  rendered PDF of the post-author-pass text. It runs as two checks in parallel on
  different prompts, which is the rule already in force: check A reads the sources,
  check B reads only the render. **The checker must have web access.** The evidence:
  Chapter 2's Stage 3 checker could not read sources, so Stage 7 redid the work and
  reversed several Stage 3 rulings, passed a cost range Stage 3 had cleared, and
  found 2 of 4 load-bearing premises failing in a source Stage 3 never read. Dan
  rules both sets of findings in one sitting; rulings are written into the register
  notes and `AIOM_Claim_Ledger.md` as now, and W14 guards them afterwards. **Standing
  rule 2 is unchanged**, and a NEW empirical claim introduced after the fact check
  still needs a source before lock. Applies from Chapter 3.

- **Decision 77. RULED 2026-09-30.** Process v4, item D-C, two parts. **First, a
  one-page chapter plan precedes drafting** and Dan approves it in one sitting: the
  opening case and its source, the teaching sections, the craft artifact, the
  registry objects rendered, the continuity promises paid or made, and a source for
  every empirical claim the chapter intends to make. **Second, Stages 1, 2 and 4
  merge into ONE review pass** after the self-checked draft: Claude reads once for
  structure (against `AIOM_Structure_v1.md` and `AIOM_Exit_Competencies_v1.md`),
  teaching quality, and voice and craft (the seven criteria, still graded one by
  one). ONE second-model package carries the three questions as separate sections,
  read independently of Claude's findings. Claude applies what is not a judgment
  call and hands Dan one decision list, ruled in one sitting. **Dan rules every
  finding and Claude rules none**, as Decision 73 required. **This SUPERSEDES the
  part of Decision 73 that kept Stages 1 and 2 separate**, ruled knowingly: that
  concern is answered by the structural questions getting their own section of the
  package and mostly moving earlier, into the plan. The evidence: on Chapter 2 the
  three passes took about six sittings and three packages, Stage 1 alone ran to
  about fifteen decisions, its package was never sent, and the longest wait of the
  chapter (80 hours) was for the Stage 2 package. Applies from Chapter 3.

- **Decision 78. RULED 2026-09-30.** Process v4, item D-D: the DRAFT step owns the
  frequency-claim sweep. A listing script reports every sentence carrying a frequency
  word (usually, commonly, often, typically, most, almost always, rarely and their
  kin), and Claude clears the whole list before Dan sees the draft: each sentence is
  cited, rewritten as a formal conditional, or cut, per standing rule 2. The list and
  its dispositions go in the review package for Dan's ruling. The script runs again
  after the author pass, before the fact check. **It reports and never fails**,
  because accurate qualification is not hedging (Prose Standard section 13) and some
  frequency words are correct precision that Dan rules on. The evidence: on Chapter
  2 no step owned these sentences, they were swept at Stages 1, 4, 6 and 7, and
  Stage 7 check B still found about a dozen, every one present since the draft.
  **This closes housekeeping item H1 from the 2026-08-31 close.** Applies from
  Chapter 3.

- **Decision 79. RULED 2026-09-30.** Process v4, item D-E: TOOLING FREEZES while a
  chapter is in flight. No new gates, no tool rewrites, no improvements. A tool
  defect found mid-chapter goes on a one-line-each "fix between chapters" list in
  `HANDOFF.md`, and the list is worked in one batch between chapters with the
  self-tests run once. **The exception is a BLOCKING defect, fixed at once**: one that
  fails a correct chapter, damages text on the way through, or hides a real defect.
  The test is whether the chapter can move forward without the fix. The evidence:
  about 15 tool defects were fixed inside Chapter 2, roughly a third of its commits,
  and two of Chapter 1's eight reopens came from tooling changed mid-chapter. The
  accepted cost is that a known, non-blocking defect can stand for up to a week.
  Applies from Chapter 3.

- **Decision 80. RULED 2026-09-30.** Process v4, item D-F: the two files every
  session reads first are cut to what binds now. **`HANDOFF.md` becomes one page**,
  under 150 lines, current state only: branch, chapter, current step, decisions
  waiting on Dan, the fix-between-chapters list (Decision 79) and the next action.
  Its history moves to `archive/HANDOFF_history_to_2026-09-30.md`, kept and not
  auto-loaded. **`CLAUDE.md` keeps the rules and loses the narratives**, target under
  400 lines: standing rules, voice, skeleton, process, build commands, repository
  map. The incident narratives move to `LESSONS.md`, read for tooling work. **No
  rule is deleted, only moved**: each keeps its one-line form in CLAUDE.md. The
  session-start hook is corrected to point at `AIOM_Prose_Standard_v2.0.md` rather
  than the retired v1 card. **Dan reviews the new CLAUDE.md, with a table of every
  rule and where it went, before it is committed.** The evidence: the two files
  totalled about 82,000 tokens, roughly seven times a chapter, read at the start of
  each of Chapter 2's six sessions, and both had begun to contradict themselves.

- **Decision 81. RULED 2026-09-30.** Process v4, item D-G: lighter record-keeping.
  **One line per finding in the checklist**: ID, what, Dan's ruling, and the commit
  that applied it; the reasoning goes in the commit message. **Rulings are applied in
  batches**, one commit per ruled list, never one per ruling. **The next package is
  built before the sitting it serves**, so a sitting never waits on Claude. Every
  checklist box and sub-box stays, so `status_check.py` still fails a box ticked
  without its ruling. The evidence: Chapter 2's checklist reached 29,254 words
  against a 7,453-word chapter, seven rulings in one Stage 2 sitting took seven
  commits in sixteen minutes, and the chapter's longest wait (80 hours) was for a
  package not yet built. **With Decisions 75 to 81 all ruled, Process v4 is adopted
  in full and applies from Chapter 3**; Chapters 1 and 2 keep the process they were
  locked under.

- **Decision 82. RULED 2026-10-01.** The word band for Chapters 3 to 15 is **6,000
  to 7,500 words**, on Decision 33's measure (the whole rendered chapter less the
  source register and SVG labels, as `voicecheck.py` prints it). Decision 33 set
  6,500 to 7,500 for Chapters 1 and 2 only, and by its own account moved the band
  to fit what those chapters became rather than to a target. Raised at Chapter 3's
  G1 (finding G1-1) at 6,364 words. A chapter is not padded to reach the floor.

- **Decision 83. RULED 2026-10-06.** The book is a living document. **Every three locked
  chapters, a holistic review** reads those chapters together (first: Chapters 1
  to 3, once Chapter 3 locks), with a whole-book pass considered each time. It
  asks two things: is there newer evidence the chapters should carry, and does any
  conclusion no longer hold. It runs as a single-file package for a checker with
  web access. Its changes to a locked chapter go through `amend.py`. Until then,
  Chapters 1 and 2 are not edited; open questions about them (the THM-004
  "Diligence" gloss, Chapter 3 finding B8) wait for that review.

- **Decision 84. RULED 2026-10-11.** Every decision put to Dan is put as a series
  of **logic gates**: one decision per gate, three options labelled A, B and C,
  one marked recommended, each option one or two lines, the path of gates shown
  first, each answer locked in one line before the next gate, and an adjusted
  answer ("A, but ...") restated and accepted. Decisions are recorded here once
  the gates are done. At a sitting the package is still built beforehand and the
  rulings still applied in one commit (Decision 81); each item needing a choice
  is put as one gate. Replaces the earlier protocol of presenting a decision with
  options, a recommendation and its reasoning in one message. The rule is
  CLAUDE.md section 5. The reason: one long answer with a large decision at the
  end is slow to read and hard to act on, and small gates let Dan steer at every
  step.

- **Decision 85. RULED 2026-10-14.** Chapter 3 is redesigned and rewritten, ruled by
  Dan in seven gates after it locked. (1) **The registry stays behind the scenes**:
  no walkthrough of it in the book; theorem panels with their IDs stay as in
  Chapters 1 and 2, and Chapter 3 explains them in one short passage. (2)
  **Competency C4 changes** to the discipline itself: place an organization's AI
  work in the five functions and tell it apart from FinOps, MLOps, AIOps and
  regulatory governance; Assessment 4 is rewritten to match (exact wording in
  the new plan). (3) **The teaching body is four tight sections**: the science and
  the practice, the five functions, the borders, the Founding Questions, with no
  new set piece. (3b) **Real reporting, one dated box per function**, in the
  five-functions section (fifty-year rule). (4) **The craft section is the
  function audit**: list a deployment's AI activities, assign each to a function
  or a neighboring discipline, mark any function nobody performs; P1 worked, P2
  completion, P3 an ownership dispute; the Part I cumulative case stays. (5)
  **The chapter reopens to Stage 0 and runs the full Process v4 cycle**; the site
  keeps serving the 2026-10-14 lock until the new version locks. Kept from the
  locked text: the opening case, the borders, the Founding Questions and the
  Klarna case. The reason: the registry is the book's justification, not its
  subject, and the walkthrough taught a skill managers do not need. Consequences
  to settle in the plan: Chapter 2's locked promise that "Chapter 3 explains"
  what THM-004 formalizes; Chapter 3's 14 rulings in the claim ledger, re-ruled
  at the new fact check; Chapter 3's continuity-ledger rows from the first lock,
  reconciled at the new lock.
- **Decision 86. RULED 2026-10-17.** On the web edition, wherever the margin
  cannot hold a sidenote (below 1420px), notes are hidden until the reader taps
  the note number; the note opens under its line, a second tap closes it, and
  several may stay open (gate 1, A). The notes are hidden only by the chapter
  script, so with no script every note shows inline as before (gate 2, A); a
  link to a note still shows it, and print shows every note. Desktop margin
  notes and the print book are unchanged. The reason: inline notes cut the
  paragraphs up on a phone and broke the reading flow (Dan). Implemented in
  AIOM_web.css section 17 and the chapter template; text unchanged (W1).
- **Decision 87. RULED 2026-10-19.** The holistic review of Chapters 1 to 3
  (Decision 83) has two jobs, run at once in one package: (1) a red-flag check,
  whether any claim has been disproven in a major way since it was written (no
  nitpicking), and (2) stronger evidence, major new reporting on large
  companies that supports a claim, or that cuts against it, in which case the
  claim is narrowed or revised. An outside checker with web access reads every
  source (gate 1, A). Only major outlets (Financial Times, Wall Street Journal,
  Bloomberg, Reuters, The Information, New York Times, The Economist) and
  first-party company material (earnings calls, filings, announcements) are
  cited; trade press may locate a story, never support it (gate 2, A). New
  evidence enters as dated boxes beside the claim it supports, or as an added
  citation on an existing sentence; body prose stays timeless (gate 3, A).
  Edits reach the locked chapters through amend.py, chapters staying locked,
  every changed page read; a red flag needing an argument rewritten, not just
  narrowed, comes back as its own gate (gate 4, A). Cases the case bank
  reserves for later chapters are not used.
- **Decision 88. RULED 2026-10-21.** The homepage is refreshed, not redesigned
  (gate 1, A). The hero headline and lede stay word for word; the buttons offer
  Chapter 1 and the newest published chapter (gate 2, A). All six sections stay;
  the "thirteen steps" text, stale since Process v4, now names the checks every
  published chapter passed, with no number (gate 3, A). Visual polish is small
  and homepage-only: a phone legend for the hero chart, the band meta line under
  its heading on a phone, unpublished chapter numbers in the folio colour
  (gate 4, B). The hero count line and the editions PDF links cover every
  published chapter, computed by the build. Ruled from before-and-after
  screenshots, all items accepted (gate 5, A).

- **Decision 89. RULED 2026-11-08.** The book moves to
  `textbook.aioperationsmanagement.ai`, superseding the domain half of
  Decision 70 (gate 1, A). It still serves at the root, so W15 and the
  no-`--base-path` rule are unchanged; `web.yml` passes only the new
  `--base-url`. The bare domain `aioperationsmanagement.ai` becomes a separate
  homepage in its own repository, because one Pages repository serves one
  address (gate 2, C). The book moves now and that repository goes up at the
  same time with a placeholder page linking to the textbook, so the bare
  domain is never blank (reframed gate 2, A). Recorded as a new Decision, with
  Decision 70 kept as history (gate 3, A). The merge waits on the `textbook`
  DNS record.

- **Decision 90. RULED 2026-12-05.** The four questions the review of Chapters 1
  to 3 left open (Decision 87) are ruled and applied through `amend.py`, each
  chapter amended once. (1) Chapter 2 says BY April, in the case title and in
  section 2.4, matching the sources and the opening sentence (gate 1, A).
  (2) Chapter 3's diligence sentence is credited to Chapter 2 ("Chapter 2 drew
  the practical reading: ..."), because THM-004 does not state it (B8); Chapter
  2 is unchanged, and the continuity ledger's THM-004 gloss keeps the theorem's
  reading only (gate 2, A). (3) Chapter 1 returns to the ruled "priced at the
  underlying API rates" (SF2, SF8: state the price, assert no mechanism) (gate
  3, A). (4) Chapter 2's P3 takes the narrowed wording ruled for Chapter 3
  (A-46): most survey respondents, not every participant (gate 4, A).

- **Decision 91. RULED 2026-12-05.** Chapter 1's running prose is re-edited
  for voice and repetition, on Dan's direction that the chapter read as stiff
  and repetitive for a first chapter. The approved section 1.3 sample set the
  register: concrete images, concede then turn, short resets, no talk about the
  chapter. Opening case, 1.1 to 1.5, craft framing and summary rewritten;
  restating paragraphs merged; every claim, figure, date and citation kept,
  the ten citations byte-identical; theorem panel, definitions, dated boxes,
  model inventory, key terms, questions and problems untouched. Dan approved
  the typeset draft (gate A). Applied through `amend.py`. Pages 10 and 15 run
  short before unsplittable dated boxes, accepted as DR3a is.
- **Decision 92. RULED 2026-12-08.** Chapter 4's plan, sitting 1, four gates,
  all A. (1) The opening case is OpenAI's Pro 200 plan, September to December
  2026, replacing spec Case 4.1, which Chapter 1 already tells. (2) The spec's
  claim that providers adopt mechanisms in a predictable order is dropped:
  THM-007 excludes any preference among mechanisms, and no source measures
  adoption order. Each mechanism is tied to the theorem condition that makes it
  available, and craft step 4 is reworded to match. (3) Outcome pricing is one
  dated box after the five mechanisms, marked in the prose as beyond THM-007's
  list. (4) LEM-013 leaves Chapter 4 for Chapter 5 or 7, chosen at that
  chapter's plan. Plan: `Drafts/Ch04_The_Playing_Field/00_Stage0_Draft/AIOM_Ch04_Plan.md`.
- **Decision 93. RULED 2026-12-08.** Competency C5 and Assessment 5 are reworded
  to match Decision 92: no prediction and no ranking. C5 now asks which
  mechanisms the provider's conditions make available; Assessment 5 asks for
  the mechanisms the loss makes available, each tied to its THM-007 condition.
  The Consolidated Spec's three matching lines changed with them. Ch4 finding S0-2.
- **Decision 94. RULED 2026-12-08.** Dan's style governance is folded into the
  prose standard (v2.1, same file): Concrete Management Prose governs, and *The
  Big Short* is a limited narrative overlay for openings, cases and dated boxes.
  His text leads the file verbatim; new section 33 adds the operating rules,
  chief among them that every cluster of facts in a case says what it shows.
  Raised from Ch4's opening case, which ran five paragraphs of facts before its
  point. Re-run matrix: voice standard change, so review applies to unlocked
  chapters (Ch4, not yet reviewed); Ch1 to Ch3 change only by Dan's amendments.
- **Decision 95. RULED 2026-12-08.** The paper changes from cream to "mauve
  archive", lightened a tinge the same day to #F2E6E9 (first pass #EFE0E3), in print and web (Dan chose option 5 of five, then gate A,
  both editions). Print tints rescaled from the cream ratios: tint-def #E8DDDF,
  tint-thm #F4E9EC, tint-fig #E3D8DA, hairline and kt-head #D2C7C9; print
  amber, teal, ink, navy, folio and axis unchanged. Web derivatives darkened to
  clear AA on every mauve surface: amber #914519, amber-fig #974014, teal
  #0C6660, folio #625A4E, axis #645A4B. Dark mode unchanged. Gates that detect
  apparatus by colour (AIOM_build.py, place.py) and web_build's figure map
  updated in the same change. Locked chapters' figure fills amended via amend.py.

Also settled, not numbered: theorem panels are labeled "Theorem n" while prose
cites registry IDs.

---

## Design system of record (D0 closed)

State: CSS at v6.9. Design spec at v6.9 plus four addenda.

What D0 proved, being the three things the system had never been tested on:
1. Figure 1.2 renders.
2. The craft section typesets using the model-answer treatment, as section 7 of
   the spec predicted.
3. A full-length chapter paginates without defect.

Standing design rules carried out of D0:
- `--tint-fig` for figure fills. Figures never use apparatus tints
  (Decision 37).
- The chapter source register is apparatus, not a slot (Decision 38).
- Theorem panels are labeled "Theorem n"; prose cites registry IDs.
- Margins are as specified; the earlier concern was unfounded (Decision 34).
- The theorem panel is a block and `break-inside: avoid` holds it
  (Decision 35). This does not generalize: WeasyPrint 69 still ignores
  `break-inside: avoid` on floated elements, which is what `place.py` exists
  for.

---

## Source apparatus (built)

- One book-wide source register: `AIOM_sources.json`.
- Citations are generated, not hand-written.
- Capture: retired by Decision 48. No snapshots are filed.
- Style: Chicago 17, notes and bibliography, with access dates (Decision 39).
- Archival standard: repealed by Decision 48. A source is sufficiently sourced
  when cited to a verified primary with an access date and cleared by two
  independent fact checks. The capture requirement of Decisions 40 and 40a is
  withdrawn; the Decision 40 source-upgrade standard survives.

Chapter 1 source state (resolved 2026-07-29, G1 cleared):
- The register carries nine sources, each cited to a verified primary and checked
  live on its access date.
- The three upgrades are done: the Microsoft 4.7 million figure is sourced to the
  FY26 Q2 earnings call (Decision 46, no filing carries it), the GitHub claim to
  the dated changelog entry, and the Altman post carries a second independent path.
- Capture is retired (Decision 48), so no snapshots are filed.

---

## Manuscript corrections of record

Logged so they are not silently reintroduced by a later edit.

1. **Cursor repricing.** Previously attributed to heavy-user cost. Truell's
   stated reason was rising tokens per request on long-horizon tasks.
   Corrected.
2. **The 4.7 million figure.** Previously attributed to GitHub. It is a
   Microsoft disclosure. Corrected.
3. Dates pinned throughout Chapter 1.

---

## Decision 27 assignments (reference)
| Lemma | Chapter gained | What it grounds |
|-------|----------------|-----------------|
| LEM-011 | Ch9 | Recorded token activity becomes measurable usage |
| LEM-001 | Ch10 | Usage growth increases cost exposure |
| LEM-003, LEM-004 | Ch11 | Rule-based differentiated treatment; capacity constraints require allocation |
| LEM-010 | Ch7 | Model substitution constrained by adequacy and switching cost |
| LEM-018 | Ch5 | Pilot cost structure is not deployment cost structure |
| LEM-013 | Ch5 or Ch7 (Decision 92) | Deployment architecture influences economics |
| LEM-014 | Ch5, Ch7 | Resource requirement differences produce cost-exposure differences |
| LEM-005 | Ch2 | Production is operated, not merely accessed |
| LEM-017 | Ch7, Ch12 | Workflow integration creates scoped operational dependency |

---

## Canonical Founding Questions (locked, Decision 22)

| # | Question | Function | Answered in | Maturity stage |
|---|----------|----------|-------------|----------------|
| 1 | Are you paying for capability you do not need, or starving work that needs more? | Sourcing | Ch7 | Governed |
| 2 | What do you expect the AI flow to consume next period, and how will you know when it deviates? | Planning and budgeting | Ch10 | Governed |
| 3 | Who consumed what last month, in service of which work? | Metering and attribution | Ch8, Ch9 | Visible, then Attributed |
| 4 | When capacity is constrained, who decides what runs first, and by what rule? | Allocation | Ch11 | Governed |
| 5 | Where, exactly, does this AI flow pay for itself, and who is on the hook for knowing? | Value boundary | Ch12 | Accountable |

Structural device: posed at the end of Ch3, resolved once each across Ch7 to
Ch12, instrumentalized as the diagnostic in Ch13, re-asked as the ninety-day
plan's targets in Ch15.

---

## Registry facts of record (verified against Registry v1.3)

- 228 objects: 200 propositions, 20 lemmas, 8 theorems.
- All eight book-mapped theorem IDs resolve. One-to-one, no orphans, no gaps.
- Appendix A scope confirmed at 28 objects.
- Dependency graph integrity verified: every internal proposition and lemma
  reference resolves. Zero dangling references.
- Keystones: **LEM-006** (buyer total cost extends beyond access price)
  underpins six theorems; **LEM-021** (ROI evaluation requires measurement
  boundary) and **LEM-002** (measurement enables visibility) underpin five each.
  These three carry the most structural load in the book.
- **LEM-015 does not exist.** IDs run LEM-001 to LEM-021 with 015 absent.
  Nothing references it. Retired, not lost.
- Axioms AX-001 to AX-035 (34 distinct) are cited as dependencies but live in
  separate canonical source files, per the workbook's own reader guide.
  Boundary set by Decision 25.
- **11 of 20 lemmas have no registry plain statement**, only a formal
  statement: LEM-002, 004, 006, 007, 008, 009, 012, 016, 019, 020, 021.
  Appendix A's verbatim reproduction is safe because all 28 have formal
  statements. Prose citation of these 11 requires a plain-language gloss
  written at drafting and marked as book-authored, not registry text.
- The workbook ships a worked recursive trace for THM-005 (`02_TRACE_EXAMPLE`),
  which is a Ch6 asset. The Ch3 trace set piece uses THM-004 and must be built
  separately. Traces for any theorem can be generated mechanically from the
  dependency graph, so Figure 3.1 is buildable from data.
- Registry grounding reaches Ch1 through Ch13 after Decision 27. Ch14 and Ch15
  carry none by design: both are Part IV institutional chapters that reprise
  established claims rather than establish new ones. Record in the method note
  so it reads as decided rather than overlooked.

Reference artifact: `AIOM_Validation_Matrix_v1.xlsx` (28 rows; exact statement,
scope conditions, dependent chapters and figures, revision trigger, plus a
Legend sheet). Working artifact only. Never book content. Keep in Drive and in
project knowledge; the Decision 27 assignments exist nowhere else.

---

## Phase 0: Foundation (DONE)
- [x] Stage 1: exit competencies (24) locked
- [x] Stage 2: course architecture locked
- [x] Stage 3: chapter structure locked (15 chapters, 4 parts)
- [x] Theorem map (8 theorems, one-to-one) locked
- [x] Coverage map (all 24 competencies placed)
- [x] Maturity model designed (Unmanaged, Visible, Attributed, Governed, Accountable)
- [x] Northmoor dataset design locked (one company, two moments)
- [x] Chapter-level outlines for all 15 chapters (Consolidated Spec, Part D)
- [x] Case bank pass 1 complete
- [x] Consolidated Spec v1.0 compiled
- [x] Addendum v1.0 ruled (M1 closed)

---

## Phase 1: Pre-drafting closeout (COMPLETE)

### M2: Registry integration + validation matrix [x]
- [x] Load founding paper and Registry v1.3 into the project
- [x] Fill the REGISTRY PULL items (Founding Questions exact wording; Decision 22)
- [x] Build validation matrix: all 28 Appendix A objects traced to ID
- [x] Confirm Appendix A scope (the 28 theorems and lemmas, verbatim)

Registry flags to carry into the Appendix A build (Phase 3):
- LEM-015 is absent from the ID sequence; skip it explicitly.
- The "20 lemmas" count is correct as an object count, but IDs run to LEM-021.
- The registry ships a worked trace for THM-005 (Ch6 asset), not THM-004 (Ch3
  trace set piece per Decision 3); the THM-004 trace must be built separately.

Documentation follow-ups (not blocking):
- [ ] Replace Consolidated Spec section B.5's placeholder gloss with the
      canonical five-question table above. The placeholder had Questions 2 and
      3 swapped relative to the manifesto.
- [ ] Mark the Part H `[REGISTRY PULL]` open items resolved.
- [ ] Upload `AIOM_Validation_Matrix_v1.xlsx` to project knowledge.

### CB2: Case-bank research pass 2 [x]
- [x] Six more classifiable value statements for the Ch6 sort-and-repair set
- [x] Positive value case with real boundaries (Brynjolfsson, Li, Raymond QJE
  2025; METR developer RCT arc as counterweight)
- [x] Opening cases for chapters that were missing one
- [x] FinOps Foundation framework text + State of FinOps 2026
- [x] Token-price volatility corrected (same-model cross-provider ~3x to 4x;
  cross-model spread is the 10x to 50x figure; keep separate in Ch2 and Ch5)
- [x] Model deprecation and forced-migration episodes (Ch7 switching
  economics). Now also formally grounded by LEM-010 per Decision 27.
- [~] Northmoor trade-name check (disclaimer written; collision check is a
  pre-print gate, not a drafting gate)

### M3: Northmoor numerical build [x]
- [x] Confirm final dataset name (Northmoor; Decision 23)
- [x] Seeded Python generator (properties A to F asserted; all pass)
- [x] Emit outputs (raw events, half-cleaned export, budget/actuals, task-class
  and tier tables plus scenarios, capstone netting, T0 diagnostic packet, keys)
- [x] Construction note written
- [ ] **Properties G, H, I per Decision 18. See open Decision 28.**

Gate cleared: Part III (Ch7 to Ch12), Ch13, and Ch15 are unblocked for
drafting. Decision 28 affects Ch9, Ch12, and Ch13 problem sets specifically.

---

## Phase 2: Drafting

### D0: Design finalization [x] CLOSED 2026-07-28
- [x] Review the Ch1 design proof and list what to change
- [x] Rule each open design question (one at a time, per protocol)
- [x] Rebuild the affected assets (CSS, figure templates, running heads)
- [x] Re-render Ch1 as the confirmed design proof
- [x] Lock the design system; record the decision

### Drafting (chapter by chapter)
Protocol: one editorial decision at a time, ruled before proceeding. Every
chapter uses the fixed six-slot skeleton, no exceptions, and runs the full
lifecycle above. Per-chapter registry grounding is in the validation matrix.
Word band: 6,500 to 7,500 for Ch1 and Ch2 (Decision 33, amended 2026-08-09),
counted as the whole rendered chapter less the source register and SVG labels.
`voicecheck.py` prints the number.
- [~] Ch1  The Category Error        (25 pages, all fifteen gates pass; 9 of 13 as of 2026-08-12, Stage 6 closed, awaiting Dan's Stage 7 and Stage 8)
- [ ] Ch2  The Flow                  (next; unblocked)
- [ ] Ch3  A Science and Its Discipline   (M2 ready; build THM-004 trace)
- [ ] Part I cumulative case
- [ ] Ch4  The Playing Field          (revisit Decision 24 here)
- [ ] Ch5  The Anatomy of Cost
- [ ] Ch6  The Nature of Value        (CB2 value statements ready)
- [ ] Part II cumulative case
- [ ] Ch7  Sourcing                   (M3 ready)
- [ ] Ch8  Metering                   (M3 ready)
- [ ] Ch9  Attribution                (M3 ready; see Decision 28)
- [ ] Ch10 Planning and Budgeting     (M3 ready)
- [ ] Ch11 Allocation and Routing     (M3 ready)
- [ ] Ch12 The Value Boundary         (M3 ready; see Decision 28)
- [ ] Part III cumulative case
- [ ] Ch13 Diagnosis and Maturity     (M3 diagnostic packet ready; see D28)
- [ ] Ch14 The Organized Buyer        (CB2 FinOps data ready)
- [ ] Ch15 Standing Up the Discipline (final exam; M3 ready)

Standing drafting tasks:
- [ ] Write plain-language glosses for the 11 lemmas lacking them, at the
      chapter where each is first cited. Mark every gloss as book-authored,
      never as registry text.
- [ ] Maintain the continuity ledger across chapters (Decision 31).

---

## Phase 3: Front and back matter
- [ ] Appendix A: 28 theorems and lemmas, verbatim (skip LEM-015, IDs run to
  LEM-021, build the THM-004 trace separately)
- [ ] Glossary (aggregated key terms from all chapters)
- [ ] Method note (include: LEM-015 retirement; the 20-lemma count against a
  21-wide ID range; the axiom-layer boundary per Decision 25; Ch14 and Ch15
  carrying no registry grounding by design)
- [ ] Index
- [ ] Bibliography, generated from the source register (Decisions 39 and 41)
- [ ] Front matter (title, preface, founding-document framing, 14-week course map)

Front and back matter clear the same lifecycle where a fact check applies
(Appendix A, method note, glossary).

---

## Phase 4: Production, QA, delivery
- [x] Render pipeline built (WeasyPrint, AIOM_book.css, AIOM_build.py, place.py
  for callout placement, fourteen-check QA suite, toolchain preflight)
- [x] Design system locked (D0)
- [ ] Validate all figures before render
- [ ] Programmatic QA (pdfplumber overflow and header checks; zero em dashes)
- [ ] Rasterized visual QA (pdf2image pixel sampling)
- [ ] Northmoor trade-name collision check (pre-print gate)
- [ ] Final PDF delivery to /mnt/user-data/outputs/

---

## Working files and restart procedure

The repository is version-controlled and is the source of truth. Work is
committed and pushed to the working branch each session, with `main` kept in
sync; nothing is downloaded or re-uploaded by hand. A fresh session clones the
repo, so the file set is already present.

Build environment and commands live in CLAUDE.md section 5; the perishable
per-session state (active branch, what is pushed, and the standing environment
reminders) lives in HANDOFF.md. This file keeps no second copy of either, since
duplication is what drifts. In particular: the fonts are committed under
`fonts/`, so `AIOM_build.py --fonts` is not run; poppler-utils installs per
session for gate 9; and a chapter builds from a repo-root copy of its stage HTML
because of the CSS-adjacency wrinkle.

File handling rules:
- The chapter HTML is the single source of truth (Decision 50). Edit it directly;
  the built HTML and PDF are generated. Do not write chapter prose to markdown,
  and never fork a chapter into a second live text. Two divergent texts is the
  exact failure the v14 episode produced.

---

## Standing rules (do not violate)
- No em dashes anywhere. Rewrite with commas, colons, periods, parentheses.
- Every empirical claim cited or cut.
- The six craft criteria in AIOM_Voice_and_Craft_v1.md bind from Stage 0, at
  drafting time, and are verified at Stage 4. Read the file before drafting.
- Fixed six-slot skeleton in all 15 chapters, no exceptions. The source
  register is apparatus, not a slot.
- Registry justifies the book; it does not organize it.
- Theorems are the only chapter-anchoring callouts. Eight, one-to-one.
  Lemmas are prose-cited by ID. Propositions are cited by ID only.
- Theorem statement form (Decision 56): more than two antecedents means scope
  first, antecedents enumerated, consequent on its own line. Render the registry
  into readable English; never change its logic.
- No chapter is Locked until it clears the full lifecycle.
- One live workplan at a time. Supersede and delete; never fork.
- One live text per chapter. Supersede and delete; never fork.
- Verify currency before reporting. A file in front of you is not necessarily
  the current file. Check the version before drawing a conclusion from it.

END OF WORKPLAN v5.
