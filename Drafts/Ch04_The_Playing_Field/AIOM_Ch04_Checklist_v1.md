# Chapter 4: The Playing Field

Editorial checklist, Process v4.

Markers: `[ ]` not started, `[~]` in progress, `[x]` passed, `[!]` failed.

PROCESS v4 (Decisions 75 to 81). Seven steps and FOUR sittings for Dan: plan
approval, review rulings, fact-check rulings, sign-off, plus his author pass.
Steps run in the order below. The Stage numbers are LABELS kept from v3 so the
tools bind unchanged; they are not the order.

| v4 step | Label here | Dan |
|---|---|---|
| 1 Plan, 2 Draft self-checked | Stage 0, Gate G1 | sitting 1, approve plan |
| 3 Review | Stage 4 | sitting 2, rule one list |
| 4 Author pass | Stage 6 | his pass, in Word |
| 5 Fact check | Stage 3 | sitting 3, rule A and B |
| 6 Production | Stage 5, Gate G2, Gate G3 | none |
| 7 Sign-off and lock | Stage 8, Stage 9 | sitting 4 |

Findings are ONE LINE EACH (Decision 81): ID, what, Dan's ruling, commit. The
reasoning goes in the commit message. The next package is built before the
sitting it serves. Tooling is FROZEN while this chapter is in flight (Decision
79): a non-blocking tool defect goes on the fix-between-chapters list in
HANDOFF.md.

Gates are mechanical and stop the chapter where it stands. Passes are judgment.

Standing rules at every step: no em dashes; every empirical claim cited,
rewritten as a formal conditional, or cut; six-slot skeleton without exception;
theorems are the only chapter anchoring callouts; the seven craft criteria in
AIOM_Prose_Standard_v2.0.md bind from Stage 0 forward.

---

## Stage 0. Plan and draft

Owner: Claude; Dan approves the plan (sitting 1)

Status: [x]        Date cleared: 2026-12-08

> v4 step 1 and 2. A one-page plan comes FIRST (Decision 77) and Dan approves it before a word is drafted, because a structural question is cheapest before the prose exists. Then Claude drafts against the fixed six-slot skeleton, with the craft standard binding from here, and clears the frequency sweep before anyone reads the draft (Decision 78). Sources verified live with an access date; no archival (Decision 48).

- [x] Plan written, one page, in 00_Stage0_Draft: opening case and its source, teaching sections, craft artifact, registry objects rendered, continuity promises paid and made, and a source for every empirical claim the chapter intends to make
- [x] Dan approved the plan (sitting 1)
- [x] Drafted against the SEVEN craft criteria in AIOM_Prose_Standard_v2.0.md, read BEFORE drafting rather than after. The voice is Concrete Management Prose
- [x] Frequency sweep cleared (Decision 78): `freqsweep.py` lists every frequency sentence and each is cited, rewritten as a formal conditional, or cut, or kept as qualification for Dan to rule; the dispositions go in the review package

Findings:

- S1-1 to S1-4: sitting 1 gates (opener, no adoption order, outcome pricing box, LEM-013 remap). All A, Decision 92. Plan approved as a whole, 2026-12-08.
- S0-1: draft written, 6,800 words; voicecheck mechanical and house style PASS; 15 print gates PASS; registry check PASS; freqsweep 23 items disposed in AIOM_Ch04_freqsweep_dispositions.md.
- S0-3: opening case and the five dated-box leads rewritten to prose standard section 33 (Decision 94), sample approved by Dan; every fact and citation kept. Re-checked: voicecheck and house style PASS, 15 print gates PASS, sweep 25 items disposed. 7,072 words.
- S0-2: competency C5 and Assessment 5 still say "predict" and "ranked", which Decision 92 ruling 2 withdrew. Ruled A: reworded, Decision 93.

---

## Gate G1. Structural gate

Owner: Claude

Status: [x]        Date cleared: 2026-12-08

> Mechanical. Runs before Dan sees the chapter, so no reading time is spent on a draft with a defect a script could find.

- [x] All six slots present, in order, correctly headed
- [x] Opening case carries a provenance line under its title
- [x] Every exit competency assigned to this chapter is addressed
- [x] Every registry ID cited resolves in AIOM_Registry_Manifest.json AND is certified (Decision 72): run registry.py --check
- [x] Tier rules hold: one theorem callout, lemmas by ID, propositions by ID
- [x] Every empirical claim carries a citation; every source carries an access date (Decision 48, no archival)
- [x] Every Slot 5 key term appears defined in the body
- [x] Zero em dashes
- [x] Word count inside the chapter target band
- [x] Gloss-less lemmas carry a book-authored gloss, marked as such
- [x] voicecheck.py mechanical bans clean before anyone reads the draft

Findings:

- G1-1: six slots in order; provenance present; C5 addressed per Decision 93; registry.py --check PASS (5 IDs, all certified, panel name exact); one theorem panel, lemmas and propositions by ID; 23 cited keys, each with an access date; all six key terms defined in the body; 0 dashes; 6,800 words (band 6,000 to 7,500); LEM-008 and LEM-012 glossed in prose; voicecheck mechanical PASS. Panel statement read against dag.aiom 9d7ee50 by hand: logic unchanged, scope moved first per rule 6.

---

## Stage 4. Review

Owner: Claude; second model reads independently; Dan rules (sitting 2)

Status: [x]        Date cleared: 2026-12-11

> v4 step 3, Decision 77. ONE pass replacing v3 Stages 1, 2 and 4: structure against AIOM_Structure_v1.md and AIOM_Exit_Competencies_v1.md, teaching quality, and voice and craft against AIOM_Prose_Standard_v2.0.md. Labelled Stage 4 because it owns voicecheck. Read ADVERSARIALLY: for each competency and each criterion quote the WEAKEST evidence and rule it, reading the per-section table rather than the chapter average. ONE second-model package carries the three questions as separate sections, read without Claude's findings, and is BUILT BEFORE the sitting (Decision 81). Claude applies what is not a judgment call and hands Dan ONE decision list; Dan rules every finding, Claude rules none, and the ruled list is applied in ONE commit.

- [x] Structure: every slot serves the chapter's stated purpose in AIOM_Structure_v1.md
- [x] Structure: every assigned exit competency is DELIVERED, not merely discussed: a reader could perform it
- [x] Structure: the anchor theorem is the right one and is load-bearing in the argument rather than decorative
- [x] Structure: ledger obligations met, no earlier chapter's term redefined, promises owed are paid, nothing belonging to a later chapter front-run
- [x] Teaching: clarity, pacing, cognitive load, example fitness and transitions carry the target reader without a stall
- [x] C1 concrete particular: every abstraction carrying argumentative weight is anchored to a named, specific instance
- [x] C2 context and stakes: every mechanism states the conditions that made it available and what it settles, not only what it does
- [x] C3 claim first: the main point of a paragraph is visible in its first sentence or two, qualifications subordinate, no throat clearing
- [x] C4 deliberate rhythm: sentence length varies, mostly 12 to 24 words, a short sentence after a long explanation, no long stretch at a uniform length
- [x] C5 paragraph close: paragraphs end on the load-bearing clause, not a trailing qualifier and not a cross-reference
- [x] C6 the guard holds in BOTH directions: no hero or villain framing, no populist register, no character-driven causation where a structural account is available, and no false sophistication, no abstraction where an ordinary word serves, no aphorism standing in for an explanation
- [x] C7 business reality first: no paragraph opens on a framework, category or conceptual distinction where a business statement is available, and every coined term arrives after the mechanism it names
- [x] Second-model package (one, three sections) returned and its findings recorded, one line each
- [x] Dan has ruled every finding (sitting 2), applied in one commit

Findings:

- S4-0: review package built 2026-12-09 (02_Stage4_Review/AIOM_Ch04_Review_package.md, by build_review.py); second-model review returned 2026-12-09 (02_Stage4_Review/AIOM_Ch04_Review_secondmodel_review.md); 30 findings, sitting 2 package AIOM_Ch04_Sitting2_package.md.
- S-1: P3 given constructed inputs plus the Anthropic menu; full five-step run, no ranking. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-2: one sentence after the panel: (i)(ii) reason, (iii) or (iv) prerequisite, used in 4.3, Table 4.1, step 4. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-3: metered pricing split into measured allowance and usage charge; both in key terms. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-4: craft intro drops "which change is coming"; 4.5 forward refs to Ch7, 8, 11, 14. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-5: narrowed: $100/$200/$500 tiers in Table 4.1 and a one-line callback per instrument in 4.4; no new boxes. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-6: Ultrafast mapped to differentiated access; "four of the five" everywhere. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-7: 4.4 compares repricing, a new tier and a charge beyond an allowance. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-8: P1 and P2 stipulate measurement and enforcement; P2 peak-hour observation; step 4 notes peak demand can come from any users. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-9: summary recalls the 1-in-10 swing from $9 margin to $3 loss; four key terms restored. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-10: question 1 asks which limit change a buyer wants in the agreement. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-11: "most subscribers" for unchanged behavior, "average" for the weighted mean; question 2 reworded. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-12: "contribution after serving cost" defined once and used in tables, steps, problems. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-13: opening separates Sept 29 announcement, Oct 30 due date, Oct 29 withdrawal; chat-cut status flagged for fact check. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-14: "draws the allowance down faster"; reversal tied to subscriber feedback. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-15: S-1 box: company-level figures, no causal link. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-16: one interpretation per source; Cursor named closest analogue; Ramp denominator named. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-17: "Billable usage is charged separately, at API rates.". Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-18: Fast premium buys speed not volume; shared limits; deferred work trades time for price. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-19: Salesforce terms read as eligibility, counting, commitment. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-20: peak-hour example: priority orders the queue, allocation decides who joins. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-21: rate limit and usage cap defined by unit, window, threshold; cap bounds cost only as a hard stop. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-22: "explains rather than predicts" paragraph cut. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-23: 4.5 ends on what a buyer's own record lets it see. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-24: as S-20. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-25: S-1 box leads with the serving-cost claim. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-26: scope exclusions merged into one sentence. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-27: as S-23. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-28: "greedy or careless vendor" removed with the cut paragraph. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-29: craft section opens on the question, then names the model. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S-30: plain transition into December. Ruled A (sitting 2, 2026-12-11). Commit: this one.
- S4-31: print gate 8 moved note 19 off its page when the developer box followed the Enterprise box; 4.4 reordered (priority before usage charge). Logged as a WeasyPrint footnote rollback for the fix list.

---

## Stage 6. Author pass

Owner: Dan

Status: [ ]        Date cleared: 

> v4 step 4, Decision 75. Dan's own pass and rewrite, in Word, through `copyedit_export.py` and `copyedit_import.py`. It sits BEFORE the fact check so that every step after it checks the text Dan wants: on Chapter 2 this pass changed 104 of 195 blocks after three checks had run. Includes the whole-chapter read the old Stage 8 was.

- [x] Unedited export round-trips at zero reported changes before the pair is trusted on this chapter
- [ ] Dan's pass imported; every block the importer refused resolved by hand
- [ ] After import, `voicecheck.py`, `claimcheck.py` and `freqsweep.py` re-run, and every new hit fixed or put to Dan

Findings:

- S6-0: export built 2026-12-11 (03_Stage6_AuthorPass/AIOM_Ch04_AuthorPass.docx); unedited round trip 238 of 238 blocks, 0 changes. At Dan's request (2026-12-11) the pass runs in a Claude doc imported from that .docx (https://claude.ai/artifact/HgePJK2H8kt8ZQMvc658Rq); its docx export round-trips through copyedit_import.py at 238 of 238 blocks, 0 changes. With Dan.

---

## Stage 3. Fact check

Owner: Dan, external (sitting 3)

Status: [ ]        Date cleared: 

> v4 step 5, Decision 76. ONE external fact check replacing v3 Stages 3 and 7, on a fresh RENDER of the post-author-pass text, never the HTML. Two checks run in parallel on different prompts: A reads the sources, B reads only the render. THE CHECKER MUST HAVE WEB ACCESS: Chapter 2's first checker could not read, and its work was redone. Labelled Stage 3 because it owns W14. Rulings go into the register notes, with the condition that would reverse them, and into AIOM_Claim_Ledger.md.

- [ ] Packet built with `factcheck_packet.py` against a fresh render, BEFORE the sitting
- [ ] Check A (reads the sources, web access confirmed) returned
- [ ] Check B (reads only the render) returned
- [ ] Dan has ruled both sets in one sitting (sitting 3); register notes and AIOM_Claim_Ledger.md updated; applied in one commit
- [ ] Any empirical claim added after this check carries a source before lock (standing rule 2)

Findings:

---

## Stage 5. Design review

Owner: Claude

Status: [ ]        Date cleared: 

> v4 step 6, with G2 and G3 in the same session. Once, after the text is final, NEVER EARLY: Chapter 2 ran it early and ran it twice. Rasterize EVERY page and read it at the size it ships at: figures, callout placement, page fill, slot openings, running heads, key-term register, against the locked design system.

Findings:

---

## Gate G2. Production gate

Owner: Claude

Status: [ ]        Date cleared: 

> Mechanical, run on the rendered PDF by AIOM_build.py. The boxes below mirror the fifteen numbered gates the tool prints, one for one, so a box cannot claim a check the tool does not perform. That drift is real: until 2026-08-05 this list claimed figure validation, widow and orphan detection, and a bottom-margin check that AIOM_build.py never ran, and those boxes were ticked by hand. Run `pip install -r requirements.txt` first; the build refuses to start without its toolchain. Two boxes are marked MANUAL: they are not automated, a human must look, and they are labelled so an open box is recorded rather than silently accepted.

- [ ] Renders under WeasyPrint without error or warning
- [ ] Gate 1, zero right-margin overflow
- [ ] Gate 2, zero em and en dashes in the rendered text
- [ ] Gate 3, running heads and folios correct and correctly sided
- [ ] Gate 4, callout placement: no splits, ordering correct after place.py
- [ ] Gate 5, font faces: expected set only, none stray inside SVG
- [ ] Gate 6, key-term register renders with correct rule and tint alternation
- [ ] Gate 7, opening-case provenance line present on page 1
- [ ] Gate 8, footnotes on the calling page, numbering sequential
- [ ] Gate 9, dated evidence boxes labelled and ruled
- [ ] Gate 10, problem labels present with their titles
- [ ] Gate 11, theorem panel intact, labelled, ruled, not split
- [ ] Gate 12, figures captioned, numbered in order, each referenced in text
- [ ] Gate 13, no text below the bottom margin, folio excluded
- [ ] Gate 14, no widows, no orphans, no section head stranded at a page foot
- [ ] Gate 15, typographic marks: zero straight quotes or apostrophes
- [ ] MANUAL, not automated: figure geometry checked by eyeball against a raster, since SVG rx renders as curve paths and does not appear in pdfplumber rects
- [ ] MANUAL, not automated: rasterized page-level visual review (pdftoppm -png -r 150), read by a human

Findings:

---

## Gate G3. Continuity gate

Owner: Claude

Status: [ ]        Date cleared: 

> Mechanical, against the running continuity ledger. Catches chapter to chapter drift here rather than at manuscript integration, where the fix would mean reopening a locked chapter. Run `python3 continuity.py <chapter.html> --chapter N`. The ledger is the authority: when a chapter and the ledger disagree the gate fails and Dan rules, and the gate never edits the ledger to make itself pass. At Stage 9, and only then, `--update` appends this chapter's terms, forward references, and registry objects, and `--pay N` marks promises the chapter has now kept.

- [ ] Check 1, no term redefined that an earlier chapter already owns
- [ ] Check 2, every forward reference this chapter makes is logged
- [ ] Check 3, every forward reference assigned to this chapter is paid
- [ ] Check 4, registry IDs logged; recurring glosses worded identically
- [ ] Check 5, Founding Question references match the canonical table exactly
- [ ] Check 6, maturity ladder language consistent with the locked five stages
- [ ] Check 7, Northmoor figures diffed against generator output
- [ ] Ledger updated at lock (continuity.py --update), glosses written by hand. DO BEFORE ticking Stage 9: this is a Stage 9 action listed here for visibility, not a G3 check, and it stays open while G3 passes.

Findings:

---

## Stage 8. Sign-off

Owner: Dan (sitting 4)

Status: [ ]        Date cleared: 

> v4 step 7. Claude sends the render plus a short diff of everything that changed since the author pass. Dan approves the whole, or names ONE structural reason and the chapter returns to the step that owns it. The full read already happened in the author pass.

Findings:

---

## Stage 9. Locked

Owner: Claude

Status: [ ]        Date cleared: 

> Frozen. Continuity ledger committed. After lock the only path is `amend.py` (CLAUDE.md section 8).

Findings:

---

## Chapter notes

Open items, deferrals, and anything a later chapter needs to know.
