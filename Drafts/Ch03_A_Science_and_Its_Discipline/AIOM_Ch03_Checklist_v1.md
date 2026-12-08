# Chapter 3: A Science and Its Discipline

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


## REOPENED 2026-10-14: Stage 0 and everything after it

Grounds: Dan, 2026-10-14: Chapter 3 redesigned and rewritten (Decision 85)

Every step from Stage 0 forward is reset to not-run. Their sub-checkboxes are cleared and their findings are archived in place, marked superseded. Steps before the reopen point are untouched and keep their passes.

Reopened by `reopen.py`. Per CLAUDE.md section 8, a reopen re-runs every step from the one that owns the change, and no chapter is Locked until every step is complete again.

| Step | Name | Was | Sub-boxes cleared |
|---|---|---|---|
| Stage 0 | Plan and draft | passed | 4 |
| Gate G1 | Structural gate | passed | 11 |
| Stage 4 | Review | passed | 14 |
| Stage 6 | Author pass | passed | 3 |
| Stage 3 | Fact check | passed | 5 |
| Stage 5 | Design review | passed | 0 |
| Gate G2 | Production gate | passed | 18 |
| Gate G3 | Continuity gate | passed | 8 |
| Stage 8 | Sign-off | passed | 0 |
| Stage 9 | Locked | passed | 0 |

---
## Stage 0. Plan and draft

Owner: Claude; Dan approves the plan (sitting 1)

Status: [x]        Date cleared: 2026-10-15

> v4 step 1 and 2. A one-page plan comes FIRST (Decision 77) and Dan approves it before a word is drafted, because a structural question is cheapest before the prose exists. Then Claude drafts against the fixed six-slot skeleton, with the craft standard binding from here, and clears the frequency sweep before anyone reads the draft (Decision 78). Sources verified live with an access date; no archival (Decision 48).

- [x] Plan written, one page, in 00_Stage0_Draft: opening case and its source, teaching sections, craft artifact, registry objects rendered, continuity promises paid and made, and a source for every empirical claim the chapter intends to make
- [x] Dan approved the plan (sitting 1)
- [x] Drafted against the SEVEN craft criteria in AIOM_Prose_Standard_v2.0.md, read BEFORE drafting rather than after. The voice is Concrete Management Prose
- [x] Frequency sweep cleared (Decision 78): `freqsweep.py` lists every frequency sentence and each is cited, rewritten as a formal conditional, or cut, or kept as qualification for Dan to rule; the dispositions go in the review package

Findings:

V2-P0. Redesign, Decision 85 (2026-10-14): plan version 2 written (`00_Stage0_Draft/AIOM_Ch03_Plan.md`), real-news candidates in `AIOM_Ch03_Redesign_examples.md`.
V2-S1. Sitting 1, 2026-10-15, one gate each, all A:
V2-S1-1. C4 reworded to the discipline itself and moved to Group 2 (Doing), number kept. Exit competencies updated.
V2-S1-1b. Assessment 4 becomes a function audit on a cited real deployment plus one defended border.
V2-S1-2. Craft example on Lindy.ai; P1 audits Uber, P2 the Australian Copilot trial (both Chapter 2 cases, already fact-checked).
V2-S1-3. Chapter 2's THM-004 promise kept by one or two sentences in 3.1, beside the passage on theorem panels.
V2-S1-4. Five key-term entries, one per function.
V2-S1-5. Planning documents updated to match: structure entry, exit competencies (four places), Consolidated Spec's Chapter 3 outline replaced by a pointer to the plan.
V2-D1. Draft written 2026-10-15, 5,637 words. Kept verbatim from the locked text (checked block by block): the opening case, the borders (now 3.3), the Founding Questions (now 3.4, one phrase changed from "the certified claims" to "the science"), discussion questions 2 to 4 (question 4 points to Section 3.2), the Klarna case. New: 3.1, 3.2 with five dated boxes (Airbnb, Pigment, DoiT, Microsoft, JPMorgan), the function audit worked on Lindy, P1 on Uber, P2 on the Australian trial, P3, the summary, nine key terms. Figure 3.1 is the old two-layer figure.
V2-D2. Sources: eight new entries, all Grade C (search only); four Chapter 2 entries carried with their verified notes; the registry entry dropped (THM-004 is named, not cited). A 36 percent DoiT figure was not used: no primary found.
V2-D3. Frequency sweep, 8 listed. F4 made exact ("at least 8 percent", from 55 plus 53); F7 made conditional ("can arrive"). Kept, 6: F1 cited and ruled; F2, F8 superlatives; F3 a quantity; F5 a logical possibility ruled at sitting 2b; F6 a statement about the procedure.
V2-D4. Print, for Stage 5 and not before (production is never run early): gate 1 flags a trailing space after "Google," in the Airbnb box; the two adjacent citations in the JPMorgan and Lindy boxes were separated, and gate 8 now passes.


ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

P0. Plan written 2026-10-01 (`00_Stage0_Draft/AIOM_Ch03_Plan.md`); four decisions and one prerequisite (registry bundle) put to Dan for sitting 1.
S1. Sitting 1, 2026-10-01: Dan accepted all four recommendations. (1) No registry counts in body prose; dated counts with the registry version in one dated box. (2) "Neither can most organizations on earth" replaced by the opener's sourced practitioner quote. (3) Part I cumulative case drafted inside Slot 6. (4) THM-002 for P2. Registry-dependent parts (3.2 trace, craft section, P1, P2) wait for the bundle; everything else drafts now.
D1. Draft written 2026-10-01, about 5,100 words (Decision 33 measure). Four marked REGISTRY PULL gaps await the bundle: the 3.2 trace with Figure 3.1, craft steps 3 and 4, P1, P2. Stage 0 stays open until they are filled.
D2. Four unsourced sentences rewritten before the sweep: "most management knowledge", "the commonest misuse", "much executive discussion", and why FinOps practitioners took on AI.
D3. Frequency sweep, 10 listed, all kept, for Dan to confirm: F1 rests on the cited 98 percent; F2, F3, F4, F5, F7 are importance, logic or quantity, not frequency; F6 is a logical possibility; F8 to F10 sit in questions and problems.
D4. Chapter 1's promise covers model internals, prompt engineering and use-case ideation as well as the spec's four neighbors; 3.5 pays both.
D5. G3 caught gloss drift: the ledger's THM-004 gloss added verbatim in 3.2. The three unpaid promises are paid in 3.2 to 3.5 and are marked at lock.
D6. Print render: 14 of 15 gates pass; gate 12 fails only on Figure 3.1, a registry gap. Production notes: page 10 short before Table 3.1; the table caption sets as body text.
D7. For Dan: locked Chapter 1 says "the AI Operations Management registry"; under this chapter's architecture the registry belongs to AI Business Economics. A candidate amendment via amend.py, his call.
D8. Registry attached (danielwipert/dag.aiom at 9d7ee50, the pinned version); all four REGISTRY PULL gaps filled from it; Figure 3.1 drawn and read on the page. Draft 6,050 words.
D9. FINDING: Chapter 2's THM-004 panel does not render the registry statement (antecedents i, iii and the consequent differ; Chapter 1's THM-009 panel is faithful). Chapter 3 renders the registry wording. Chapter 2 fix put to Dan.
D9 ruled 2026-10-01: Dan approved. Chapter 2 amended (commit 0493409): panel now identical to Chapter 3's, three sentences aligned; all mechanical checks pass and the panel page was read on a raster.
D10. Frequency sweep re-run after the gaps: 13 listed, 3 new (F2 "sometimes other lemmas", F5 and F10 "in practice"), all structural or logical, all kept.
D7 ruled 2026-10-01: Dan approved; Chapter 1 amended to "the AI Business Economics registry", commit d9e3922.

---

## Gate G1. Structural gate

Owner: Claude

Status: [x]        Date cleared: 2026-10-15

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

V2-G1. 2026-10-15: ten of eleven boxes pass. Open: the word count, 5,637 against the 6,000 to 7,500 band (Decision 82), put to Dan. Tier rules hold with no theorem callout, by design (Decision 85).
V2-G1-1. Word band. Dan: A, 2026-10-15, accept 5,637 below the floor; Decision 82 forbids padding, and words added later come from a teaching gap the review finds. G1 passed.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

G1-1. All boxes pass except the word band: Decision 33 sets 6,500 to 7,500 for Chapters 1 and 2 only. Chapter 3 is 6,050. Band put to Dan at sitting 2; G1 stays open until ruled.
G1-1 ruled 2026-10-01 as Decision 82: band 6,000 to 7,500 for Chapters 3 to 15. Chapter 3 at 6,401 passes. G1 passed.
G1-2. Key term "Falsifying case" absent from the body; body aligned to the term.

---

## Stage 4. Review

Owner: Claude; second model reads independently; Dan rules (sitting 2)

Status: [x]        Date cleared: 2026-10-17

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

V2-R0. Second-model package built 2026-10-17 by 02_Stage4_Review/build_review_v2.py: AIOM_Ch03_Review_v2_package.md, one file, three sections (structure, teaching, voice and craft), the chapter with Table 3.1 patched in, the reference extract (structure, C4, plan v2, craft criteria) and the Chapter 1 exemplar. No Claude findings in it (Dan: A). Waiting on Dan to run it.
V2-R1. Second-model review received 2026-10-17 (AIOM_Ch03_Review_v2_secondmodel.md): 21 findings, every quote verified against the text. Six group gates for Sitting 2 in AIOM_Ch03_Sitting2_v2_decisions.md.
V2-S2. Sitting 2, 2026-10-17, six group gates, Dan: A on all six. Applied in this commit (32 edits); rulings file AIOM_Ch03_Sitting2_v2_decisions.md.
S-1 "no one" from a silent record: three marks (performed, partly performed, not shown), "not named". Accept. This commit.
S-4 Lindy routing vs Uber sourcing: one rule, buying capacity is sourcing. Accept. This commit.
S-14 first-gap rule; P1 comparison needs no team record. Accept. This commit.
S-2 opening case overclaim: "This book sets out both." Accept. This commit.
S-13 worked border case and provisional rule in 3.3 (constructed). Accept. This commit.
S-3, S-15 Cursor check paragraph in 3.1, Chapter 1 facts, truell-2025-pricing in the ruled SF2/SF8 form ("priced", no billing mechanism). Accept. This commit.
S-21 3.2 opens on a manager. Accept. This commit.
S-16 budget sentence names the comparison. Accept. This commit.
S-5 one body sentence before the DoiT box. Accept. This commit.
S-8 Klarna case marks reported versus assumed. Accept. This commit.
S-9 provider figures count when kept and checkable. Accept. This commit.
S-10 invoice by use versus by seat. Accept. This commit.
S-11 "can", best month. Accept. This commit.
S-20 "sourcing done well" withdrawn. Accept. This commit.
S-6 registry sentences cut from the summary. Accept. This commit.
S-7 key term "Holding value to account" added. Accept. This commit.
S-12, S-19 overview paragraphs merged, close on consequence. Accept. This commit.
S-17, S-18 deliberate. Keep. No change.
V2-S2-1. Post-sitting checks: voicecheck clean; freqsweep 7, the new "settles most cases" (3.3) reworded to "decides where an activity sits"; 6 kept as at V2-D3. chapter_check 0 broken. Word count 6,066, now inside the band. Anchor-theorem box ticked as not applicable: no anchor by design (Decision 85).

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

R0. Independent review 2026-10-01, 44 findings (02_Stage4_Review/AIOM_Ch03_Review_claude_findings.md). Applied: R-1, R-3 to R-8, R-11, R-13, R-17, R-18, R-21 to R-24, R-26, R-28 to R-33, R-35 to R-37, R-39 to R-43, R-15 wording; R-12, R-38 resolved by those; R-19, R-20, R-44 noise. Eleven decisions to Dan (AIOM_Ch03_Sitting2_decisions.md). Second-model review not yet run.
S2. Sitting 2 (Claude's list), 2026-10-01: Dan accepted all eleven recommendations. Applied: band ruled (Decision 82); registry private, so 3.1 states Appendix A reaches lemma level; R-9 sentence cut; R-10 clause added; R-14 Klarna wording; P1 on LEM-020 and Q4 kept, recorded in the plan; R-25, R-27, R-34 kept; all 16 frequency hits kept. The second-model review is still outstanding, so Stage 4 stays open.
T1. Tool fix under the blocking exception (Decision 79), 2026-10-01: copyedit_import.py read a Word paragraph split as deleting the second half and would have written it. Reproduced on this chapter's export, fixed to refuse the block as a SPLIT, verified: split refused, --apply writes nothing, clean round trip still zero.
R0a. Self-caught while applying: P1 paraphrases of PROP-039 and PROP-041 were written from names and overstated; corrected against the statements.
R0b. Print after fixes: gate 4 now fails (one callout split) and page 13 runs 388pt short before Table 3.1. Both are pagination, left to the production step after the author pass.
S2b-0. External reviews 2026-10-06: one-file package (AIOM_Ch03_Review_package.md); second model 26 findings, Sonnet subagent 24 plus a second pass of 22. Table 3.1 findings (E-2, E-3, S-4) were extraction artifacts: prose_extract.py drops tables (fix-between list). Merged list AIOM_Ch03_Sitting2b_decisions.md.
S2b. Sitting 2b, 2026-10-06: Dan accepted all recommendations (A1 to A5, B1 to B18). Applied in one commit, except B8: the "Diligence" sentence is the THM-004 gloss fixed by locked Chapter 2 and checked by G3, so it stays; removing it is a Chapter 2 amendment, put to Dan separately. B3 cut the 3.3 tail, and the Chapter 2 promise it paid (ledger, "formalizes the economic consequence of the third flow's asymmetry") moved to 3.2 beside the proof. B14 names the record flow and leaves the other mappings to question 4, reworded, so the question is not answered in 3.4. B15's worked contextual line sits in P2 (LEM-020), because the only other contextual edge in the registry is to THM-001, which is not certified. B13 trims not needed: 7,038 words. Freqsweep 18 hits, the 5 new ones logic or structure, kept.
SR0. Scoped re-review (re-run matrix: body prose edited after the review), 2026-10-13: package `02_Stage4_Review/AIOM_Ch03_Review_scoped_package.md`, built by `build_scoped_review.py`, carries all 35 passages sitting 3 changed (Groups 1 to 3, not Group 3 alone), before and after, for one second model. Stage 4 stays ticked; findings go to Dan.
SR1. Scoped re-review returned 2026-10-13, 13 findings (`02_Stage4_Review/AIOM_Ch03_Review_scoped_secondmodel.md`). Dan ruled A (accept all 9 fixes, keep 4). One line per finding:
SR-1. Cut restated LEM-021 sentence (3.4). Accept.
SR-2. 3.6 opening no longer repeats the next paragraph. Accept; ledger FC3-B26 restated.
SR-4. 3.3 non-claims: provenance of the three-flows exclusion joined to it. Accept; ledger FC3-R1 restated.
SR-5. Craft: "where the lemma's support stops". Accept.
SR-6. 3.3 flat fee: a deployment under the contract is the falsifying case. Accept.
SR-10. P2 step 3 split in two. Accept.
SR-11. 3.4: Chapter 1's conditions lead the sentence. Accept.
SR-12. Opening case: repeated "one practitioner" removed. Accept.
SR-13. 3.4 two layers: opens on the business mechanism. Accept.
SR-3, SR-7, SR-8, SR-9. Deliberate per reviewer. Keep.
A4-note. Assessment 4 (THM-008, competency C4) must supply THM-008's propositions: the registry is private and Appendix A stops at lemma level (sitting 2, item 2).

---

## Stage 6. Author pass

Owner: Dan

Status: [x]        Date cleared: 2026-10-17

> v4 step 4, Decision 75. Dan's own pass and rewrite, in Word, through `copyedit_export.py` and `copyedit_import.py`. It sits BEFORE the fact check so that every step after it checks the text Dan wants: on Chapter 2 this pass changed 104 of 195 blocks after three checks had run. Includes the whole-chapter read the old Stage 8 was.

- [x] Unedited export round-trips at zero reported changes before the pair is trusted on this chapter
- [x] Dan's pass imported; every block the importer refused resolved by hand
- [x] After import, `voicecheck.py`, `claimcheck.py` and `freqsweep.py` re-run, and every new hit fixed or put to Dan

Findings:

V2-A0. 2026-10-17, Dan: A, the author pass in markdown, not Word. Chapter-local wrapper 03_Stage6_Author_Pass/md_author_pass.py (shared pair unchanged, Decision 79): same blocks, same manifest, copyedit_import's matcher with a markdown reader. Unedited round trip: 220 blocks, 0 changes. Controls: a one-word edit applied (1 span); hard-wrapped lines 0 changes; a split refused; a deleted tag refused as a structure change. Files sent: AIOM_Ch03_v2_author_pass.md and _render.pdf (reading copy; print gates 1, 4, 8 flag layout, Stage 5 items).
V2-A1. 2026-10-17, Dan's pass imported (03_Stage6_Author_Pass/AIOM_Ch03_v2_author_pass_DAN_EDIT.md): 220 of 220 blocks matched, 75 blocks edited, 310 spans. The importer refused 11 spans that cross inline markup (.nb, cite); applied by hand (10 replacements), then the remaining 299 by the importer. Re-export against Dan's file: 0 differences. 6,087 words.
V2-A2. voicecheck failed a correct chapter: "Part I’s" read as a contraction. Fixed at once under the blocking exception (voicecheck.py, possessive of a part label skipped); negative control "I’m" still fails; Ch01, Ch02, Ch03 chapter_check 0 broken.
V2-A3. freqsweep 7: new F2 "in practice" is an idiom, not a frequency claim; the other 6 as at V2-D3.
V2-A4. claimcheck: FC3-A3, A6, B10 REQUIRED strings reworded by Dan; each keeps its narrowing and none carries its FORBIDDEN text. Re-ruled at the fact check. FC3-R1, B4, B13, B21: their sentences were cut in the redesign; superseded at the fact check.
V2-A5. G3: THM-004 gloss drift (Dan merged the two locked gloss sentences). Dan: A, Chapter 2's two sentences restored; any improvement waits for the Chapters 1 to 3 review (Decision 83). G3 passes. Stage 6 passed.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

A1. Import 2026-10-12: 278/278 blocks, no splits, 106 edited; 674 spans placed, 9 refused (inline markup or entity) applied by hand verbatim; re-extract matches the docx in 0/278 differing blocks (control: 106). Commit 3c0afca.
A2. voicecheck: new 'the reader' in 3.2. Dan: A, 'a reader'. Commit 8e7b4ff.
A3. freqsweep: new 'often remain informal' in 3.1. Dan: A, 'can remain informal'. Commit e8fc636.
A4. freqsweep: new 'a common objection' in 3.3. Dan: A, 'an objection'. This commit. Remaining 15 hits are rewordings of those kept at S2b.

---

## Stage 3. Fact check

Owner: Dan, external (sitting 3)

Status: [x]        Date cleared: 2026-10-17

> v4 step 5, Decision 76. ONE external fact check replacing v3 Stages 3 and 7, on a fresh RENDER of the post-author-pass text, never the HTML. Two checks run in parallel on different prompts: A reads the sources, B reads only the render. THE CHECKER MUST HAVE WEB ACCESS: Chapter 2's first checker could not read, and its work was redone. Labelled Stage 3 because it owns W14. Rulings go into the register notes, with the condition that would reverse them, and into AIOM_Claim_Ledger.md.

- [x] Packet built with `factcheck_packet.py` against a fresh render, BEFORE the sitting
- [x] Check A (reads the sources, web access confirmed) returned
- [x] Check B (reads only the render) returned
- [x] Dan has ruled both sets in one sitting (sitting 3); register notes and AIOM_Claim_Ledger.md updated; applied in one commit
- [x] Any empirical claim added after this check carries a source before lock (standing rule 2)

Findings:

V2-FC0. 2026-10-17, packages built in markdown (Dan) by 04_Stage3_Fact_Check/build_packages_v2.py from a fresh render of the post-author-pass text: AIOM_Ch03_v2_Stage3_package_A.md (reads sources: the six Grade C boxes first, then the four rewritten sentences, carried sources, Table 3.1 added from the live text) and _B.md (render only; leak control passes). The register's _README key, renamed _comment by the redesign script, was restored so factcheck_packet.py could read it.
V2-FC1. 2026-10-17, check A (web access: yes) 55 findings: 35 verified, 9 partly, 3 contradicted, 8 cannot confirm. Check B 19 findings. Six group gates for Sitting 3 in 04_Stage3_Fact_Check/AIOM_Ch03_v2_Sitting3_decisions.md.
V2-S3. Sitting 3, 2026-10-17, six group gates, Dan: A on all six; applied in this commit (24 prose edits).
G1 A-21 JPMorgan "stale" was the CFO's own estimate. Accept. This commit.
G1 A-26, A-52 Lindy moved most traffic, Sonnet kept: audit reworked (routing partly performed; 2 and 2 of the Founding Questions); new source lindy-2026-migration. Accept. This commit.
G1 A-45 P2 "independent" evaluation, reintroduced by Claude: now jointly delivered. Accept. This commit.
G2 A-3 Airbnb, A-16 and B-18 Microsoft, A-23 JPMorgan, A-38 and B-2 Cursor, A-46 Australian trial: narrowed. Accept. This commit.
G3 A-28 to A-31, A-24, A-25 Lindy: 100x, return, future spend and April cut; NPR's size and role; cnbc-2026-lindy dropped. Accept. This commit.
G4 A-13, B-11 DoiT; B-12 Pigment; A-53 cite; A-54 invoices; B-1 allocation rule widened; B-3 table cite; B-15 Klarna; B-16 Uber. Accept. This commit.
G5 B-5, B-6, B-7, B-8, B-9, B-13, B-14, B-17, B-19, A-4, A-49. No change, reasons in the decisions file.
G6 Ledger: FC3-A3, A6, B10 re-ruled; R1, B4, B13, B21 superseded; eight FC3V2 rulings added; register notes record check A. Accept. This commit.
V2-S3-1. Post-sitting checks: claimcheck PASSED (18 rulings); W14 control (restoring "independent") fails as it must; voicecheck clean; G3 passes; freqsweep 11, new F7, F8, F9, F11 are the ruled cited wording; chapter_check 0 broken; 6,118 words. Ch2 P3 "a few times a week or less" and Ch1 Cursor wording join the Ch1 to 3 review list.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

F0. Packages built 2026-10-13 from a fresh render (gate 8 fails on footnote 7, pagination, booked to Stage 5): one file each, A (render text + packet) and B (render text only), by `04_Stage3_Fact_Check/build_packages.py`. Table 3.1's three citations added by hand (packet tool skips tables). Registry passages checked by Claude against dag.aiom 9d7ee50: all match except R-1, "every claim's non-claims" (LEM-015, THM-003 empty, both uncertified), for Dan.
F1. Checks returned 2026-10-13: A (web access yes) 13 findings, 6 verified, 6 partly supported, 1 cannot confirm (Gartner blocked, Cisco corroborates), none contradicted; B 36 findings. Sitting 3 list with recommendations: `04_Stage3_Fact_Check/AIOM_Ch03_Sitting3_rulings.md`.
S3. Sitting 3, 2026-10-13: Dan ruled Groups 1, 2 and 3 A (every recommendation). Applied commit 1eca9c9; para split (gate, A) in the next commit. One line per finding:
S3-A1/B30. Mission wording quoted exactly ("the value of cloud/technology"). Accept. Ledger FC3-A1.
S3-A2/A5. Survey figures and quotation verified in the report. Record. Register note.
S3-A3. Central finding recast to the expansion of FinOps into AI. Accept. FC3-A3.
S3-A4. Mission source replaced by the Foundation's own announcement. Accept. Register.
S3-B2. Provenance banner now says checked against the report. Accept (banner, not body). FC3-B2.
S3-B10. "nearly all of the survey's respondents"; gloss "respondents". Accept narrowed. FC3-B10.
S3-A6/B12. "few lines of code" cut; new source finops-definition-2024; 3.5 matched. Accept narrowed. FC3-A6.
S3-A7/A8/B11. Definition verified; table cell carries value purpose; opening "FinOps ... not built to govern". Accept.
S3-A13/B9. Table "grew from managing cloud cost and usage"; one remark not generalized. Accept narrowed.
S3-A9/B36. Gartner cannot confirm (Cisco corroborates); cell follows reproduced wording; gloss "Gartner's definition". Accept. Grade C.
S3-A10. Kreuzberger verified. Record.
S3-A11/B28. Klarna figures verified; resolution time attributed. Accept.
S3-A12. "powered by OpenAI". Accept. FC3-A12.
S3-B29. Case tasks: "the announcement"; "would be metered". Accept narrowed.
S3-R1/B15. Non-claims of every certified claim; record not exhaustive. Accept. FC3-R1.
S3-B4. Dated box: 9 of 11 theorems, 20 of 21 lemmas certified. Accept. FC3-B4.
S3-B14. Status computed; no one enters the status by hand. Accept narrowed.
S3-B17. "any certified theorem" (twice). Accept.
S3-B18. "a circular chain of recorded support" (zero cycles in the registry). Accept narrowed.
S3-B25. Disagreement over a proposition names the deciding fact. Accept.
S3-B13. Value boundary: book's practice separated from LEM-021, key term matched. Accept. FC3-B13.
S3-B21. P2 steps 3 and 6 state THM-002's risk. Accept. FC3-B21.
S3-B23. P1 step 2 states LEM-020's scope. Accept.
S3-B22. P1 "Its scope adds a requirement". Accept, P1 only.
S3-B7. Craft section: cut "the theorem says nothing about it" and the pilot sentence. Accept narrowed.
S3-B19. Flat-fee case recast. Accept. Para over 150 words, split (gate, A).
S3-B24. Procedure step 1: a name is a label. Accept (gloss, name untouched).
S3-B6, B8, B5, B16. Keep: proof record, scope and locked Ch2 wording support the text.
S3-B1. Caption and 3.6 no longer say the science establishes what is true. Accept. FC3-B1.
S3-B3. "each formal result the book presents" (3.1, summary). Accept narrowed.
S3-B27. "careful execution does not repair" (3.1, 3.4). Accept. FC3-B27.
S3-B31, B32, B33, B34. Practice not presented as fact; Chapter 1 conditions; example labelled; start of the discipline. Accept.
S3-B35. "A costly misreading". Accept. FC3-B35.
S3-B26. Five questions "from an organization's own records" (3.6). Accept. FC3-B26.
S3-B20. Keep: the book's argument.
S3-NEXT. Group 3 edited teaching prose after the review: scoped matrix re-runs the review for those passages before Stage 5.

---

## Stage 5. Design review

Owner: Claude

Status: [x]        Date cleared: 2026-10-17

> v4 step 6, with G2 and G3 in the same session. Once, after the text is final, NEVER EARLY: Chapter 2 ran it early and ran it twice. Rasterize EVERY page and read it at the size it ships at: figures, callout placement, page fill, slot openings, running heads, key-term register, against the locked design system.

Findings:

V2-P1. Gate 4: place.py moved the AI Operations Management callout two paragraphs later, inside its section; no other gate moved. Commit 331ea6c.
V2-P2. Gate 1: a space hanging after "Google," between two inline spans, past the margin on page 6; the raster shows nothing visible. Gate 1 now skips whitespace (blocking exception); its control still fails; print selftest 23/23. Commit 331ea6c.
V2-P3. Every page read at 75 dpi (24 pp). Short pages: 9 (Figure 3.1 does not fit below its reference) and 11 (before Table 3.1, DR3a). Moving the figure anchor one paragraph later was built and measured: page 11 fell to about a fifth full, so the current layout is kept. Callouts clear of the dated boxes (G-I). Figure 3.1 legible as at the first lock (P6 there).
V2-P4. Airbnb register title corrected to the headline check A read. Commit 331ea6c.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

P1. Gate 4: place.py could not name the split callout (wrapped term read interleaved). Fixed under the blocking exception: term read line by line. Callout moved one paragraph earlier, no text change. Commit 307d5a9.
P2. Gate 8: footnote 6 off page 2. Four glosses built and measured; footnote 5's gloss shortened to "The Foundation's definition." clears it. Commit 307d5a9.
P3. Page fill measured directly (the build advisory reports only page 15): pages 7, 13, 15 short before Figure 3.1, Figure 3.2 and Table 3.1. Figure 3.1 later splits the AI Business Economics callout, no fix in section; Figure 3.2 later strands the table caption. Kept: 7 at 207pt, 13 at 266pt, 15 at 353pt (DR3a, short page before a whole table).
P4. Cumulative case provenance set at 10pt (.problem > p beat p.provenance). Dan: A, CSS v7.2 .problem > p.provenance. Ch1, Ch2 pixel-identical.
P5. Table 3.1 caption had no rule (body text) and could strand. Dan: A, CSS v7.2 p.caption (figcaption style, break-before: avoid); Figure 3.2 kept at its reference. Ch1, Ch2 pixel-identical.
P6. Every page read at 75 dpi; figures at 150 dpi. Figure 3.1's smallest text 5.2pt (Ch2 minimum 6.0), legible on the raster. Kept.
P7. Observation, not fixed: the "Craft section" slot label sits close under the paragraph before it (base .slot-label has no top margin). Design system; fix-between-chapters list.

---

## Gate G2. Production gate

Owner: Claude

Status: [x]        Date cleared: 2026-10-17

> Mechanical, run on the rendered PDF by AIOM_build.py. The boxes below mirror the fifteen numbered gates the tool prints, one for one, so a box cannot claim a check the tool does not perform. That drift is real: until 2026-08-05 this list claimed figure validation, widow and orphan detection, and a bottom-margin check that AIOM_build.py never ran, and those boxes were ticked by hand. Run `pip install -r requirements.txt` first; the build refuses to start without its toolchain. Two boxes are marked MANUAL: they are not automated, a human must look, and they are labelled so an open box is recorded rather than silently accepted.

- [x] Renders under WeasyPrint without error or warning
- [x] Gate 1, zero right-margin overflow
- [x] Gate 2, zero em and en dashes in the rendered text
- [x] Gate 3, running heads and folios correct and correctly sided
- [x] Gate 4, callout placement: no splits, ordering correct after place.py
- [x] Gate 5, font faces: expected set only, none stray inside SVG
- [x] Gate 6, key-term register renders with correct rule and tint alternation
- [x] Gate 7, opening-case provenance line present on page 1
- [x] Gate 8, footnotes on the calling page, numbering sequential
- [x] Gate 9, dated evidence boxes labelled and ruled
- [x] Gate 10, problem labels present with their titles
- [x] Gate 11, theorem panel intact, labelled, ruled, not split
- [x] Gate 12, figures captioned, numbered in order, each referenced in text
- [x] Gate 13, no text below the bottom margin, folio excluded
- [x] Gate 14, no widows, no orphans, no section head stranded at a page foot
- [x] Gate 15, typographic marks: zero straight quotes or apostrophes
- [x] MANUAL, not automated: figure geometry checked by eyeball against a raster, since SVG rx renders as curve paths and does not appear in pdfplumber rects
- [x] MANUAL, not automated: rasterized page-level visual review (pdftoppm -png -r 150), read by a human

Findings:

V2-G2-1. AIOM_build.py on the final text: QA PASSED, fifteen of fifteen, 24 pages, 26 footnotes on their calling pages. Gate 11 has no panel to check, by design (Decision 85). Web preview of Chapter 3 alone: every gate passes but W9, which looks for a theorem on the landing page and finds none, because the lead chapter of a one-chapter preview is Chapter 3. Preview of Chapters 1 to 3 together, as the site leads with Chapter 1: WEB GATES PASSED, W1a identical text, W14 18 rulings hold, W17 print edition 24 pp. Web selftest 114/115: the snapshot control expects a reopened chapter not to be materialized, while snapshot.py serves its last lock by design; wrong since the 2026-10-14 reopen, on the fix-between-chapters list. The site build serving Ch3's last lock fails W14 against the new rulings until relock: do not merge to main before Stage 9.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

G2-1. AIOM_build.py on the final text: QA PASSED, fifteen of fifteen, 27 pages, 22 footnotes all on the calling page. Web preview W1 to W17 passed, none skipped (W6, W15, W16 ran in a browser). Site build and both self-tests passed (print 23/23 controls). MANUAL items done: figure geometry read on the raster, every page read, figure legibility checked (P6).

---

## Gate G3. Continuity gate

Owner: Claude

Status: [x]        Date cleared: 2026-10-17

> Mechanical, against the running continuity ledger. Catches chapter to chapter drift here rather than at manuscript integration, where the fix would mean reopening a locked chapter. Run `python3 continuity.py <chapter.html> --chapter N`. The ledger is the authority: when a chapter and the ledger disagree the gate fails and Dan rules, and the gate never edits the ledger to make itself pass. At Stage 9, and only then, `--update` appends this chapter's terms, forward references, and registry objects, and `--pay N` marks promises the chapter has now kept.

- [x] Check 1, no term redefined that an earlier chapter already owns
- [x] Check 2, every forward reference this chapter makes is logged
- [x] Check 3, every forward reference assigned to this chapter is paid
- [x] Check 4, registry IDs logged; recurring glosses worded identically
- [x] Check 5, Founding Question references match the canonical table exactly
- [x] Check 6, maturity ladder language consistent with the locked five stages
- [x] Check 7, Northmoor figures diffed against generator output
- [x] Ledger updated at lock (continuity.py --update), glosses written by hand. DO BEFORE ticking Stage 9: this is a Stage 9 action listed here for visibility, not a G3 check, and it stays open while G3 passes.

Findings:

V2-G3-1. Ledger reconciled for the redesign, as plan v2 states: 12 registry terms, 13 registry glosses and 5 forward references whose sentences were cut removed; AI Operations Management and Value boundary definitions updated to the chapter. G3 PASSED on Chapters 1, 2 and 3. The six new key terms and new forward references are written at Stage 9 by --update; the eighth box stays open for it.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

G3-1. Three promises owed to Ch3 verified kept in substance (Ch1: 3.5 says where each subject ends; Ch2: 3.2 and 3.3 on the third flow; Ch2: 3.4 names the discipline, now "addresses" the error after B-32) and marked paid with continuity.py --pay 3.
G3-2. THM-004 gloss drift: the author pass rewrote the gloss locked Chapter 2 fixed. Dan: A, ledger wording restored in 3.2; the B8 question stays with the holistic review (Decision 83). G3 PASSED. The eighth box stays open for Stage 9.
G3-3. Lock: continuity.py --update appended 16 terms, 21 forward references, 13 registry objects; the 13 glosses written by hand from the chapter's own restatements (craft section step 4, P1 step 4, P2 step 2, key terms). G3 re-run: 0 drifted, PASSED.
G3-4. Lock: the update logged Ch3's 14 back-references to Ch1 (5) and Ch2 (9) as open, which failed G3 on both locked chapters. All 14 are references back to locked text; spot-checked the two flagged by check B (Ch2's budget case, Ch1's Cursor licenses). Marked paid with --pay 1 and --pay 2, as Ch2 did at its lock. No other open rows pointed at Ch1 or Ch2.

---

## Stage 8. Sign-off

Owner: Dan (sitting 4)

Status: [x]        Date cleared: 2026-10-17

> v4 step 7. Claude sends the render plus a short diff of everything that changed since the author pass. Dan approves the whole, or names ONE structural reason and the chapter returns to the step that owns it. The full read already happened in the author pass.

Findings:

V2-SO1. Sitting 4, 2026-10-17: Dan approved the whole (gate, A).

V2-SO0. Package built 2026-10-17 in 08_Stage8_Sign_Off/ by build_signoff_v2.py: the final render (24 pp, fifteen print gates pass) and a diff since the author-pass import (d9246f4), 18 changes by step (THM-004 reading: 1, Sitting 3: 17, production: 0), plus 2 passages moved with no words changed.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

SO0. Package built 2026-10-14 in `08_Stage8_Sign_Off/` by `build_signoff.py`: the final render (27 pp, fifteen print gates pass) and a diff since the author pass (b56819c), 45 changes by step (Sitting 3: 34, scoped re-review: 9, production: 2), plus one move with no words changed.
SO1. Sitting 4, 2026-10-14: Dan approved the whole (gate, A).

---

## Stage 9. Locked

Owner: Claude

Status: [x]        Date cleared: 2026-10-17

> Frozen. Continuity ledger committed. After lock the only path is `amend.py` (CLAUDE.md section 8).

Findings:

V2-L1. Locked 2026-10-17 (redesign, Decision 85). continuity.py --update: 6 terms, 11 forward references; back-references to Chapters 1 and 2 spot-checked and paid (--pay 1, --pay 2), as at the first lock. Final checks in the lock commit message.

ARCHIVED 2026-10-14, superseded by the reopen at Stage 0. The record below describes a version of the chapter that no longer exists. It is kept because it states what was examined and how it was ruled, which the re-run should not have to rediscover. It is NOT evidence that this step has passed.

L1. Locked 2026-10-14. Ledger committed; final checks in the lock commit message.

---

## Chapter notes

Open items, deferrals, and anything a later chapter needs to know.

---

## Amendments after lock

Edits made after Stage 9 by Dan, the author and final editor, whose
edit is approved by definition and supersedes. No step is reopened.
The mechanical gates were run and passed on each one; nothing here
was reviewed for editorial merit, because that judgment is Dan's and
was already exercised. Written by `amend.py`.
**2026-10-19.** Review of Chapters 1 to 3 (Decision 87): two dated boxes added in section 3.2, ServiceNow at metering and attribution, AT&T at allocation and routing, with four new sources; wording as checked by the outside check and ruled at the sitting of 2026-10-19.
**2026-12-05.** Decision 90, item 2: section 3.1 credits the diligence sentence to Chapter 2 ('Chapter 2 drew the practical reading: ...'), since THM-004 does not state it (B8); the continuity ledger's THM-004 gloss keeps the theorem's reading only.
**2026-12-08.** Figure fill moved to the mauve tint-fig #E0D2D4 (Decision 95); no text change.
**2026-12-08.** Figure fill follows the lightened mauve tint-fig #E3D8DA (Decision 95); no text change.
