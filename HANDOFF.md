# Session handoff

Last updated: 2026-12-11. **One page, current state only (Decision 80).** The
protocol is CLAUDE.md section 13. The full history to this date is
`archive/HANDOFF_history_to_2026-09-30.md`: read it for the story of a specific
finding, never for the current state. Keep this file under 150 lines; a durable
rule goes to CLAUDE.md, a lesson to LESSONS.md, and a closed item is deleted.

## Repository state

- **Session 2026-12-08, branch `claude/ch04-plan`:** Chapter 4 plan v1 written
  (Process v4 step 1) and sitting 1's four gates ruled, all A (Decision 92).
  Plan approved 2026-12-08. Checklist generated; Stage 0 draft written
  (`AIOM_Ch04_draft.html`, 6,800 words), all mechanical checks run. S0-2
  ruled (Decision 93: C5 and Assessment 5 reworded). Stage 0 and G1 PASSED.
  Prose standard v2.1 with Dan's style governance (Decision 94); Ch4 opener
  and dated boxes rewritten to it. Paper changed to mauve archive #EFE0E3,
  print and web (Decision 95); Ch1 to Ch3 figure fills amended via amend.py.
  Web gates and both selftests PASS (115 and 23 controls). Merged to main
  2026-12-09; branch `claude/ch04-plan` is retired once Dan deletes it.
- **Session 2026-12-09 to 11, branch `claude/ch04-review`:** table captions
  added; review package built; second-model review returned (30 findings).
  Sitting 2 ruled all six group gates A (S-5 narrowed); all 30 applied in one
  commit. Stage 4 PASSED 2026-12-11 (3/10). Chapter 7,476 words; voicecheck,
  registry and the 15 print gates PASS (p17 short page before Table 4.2, DR3a).
- **Session 2026-12-05:** the four questions the review left open are ruled
  (Decision 90, all A) and applied through `amend.py`, one amendment per
  chapter, every gate passing. Merged as PR 6. Dan: delete branch
  `claude/decision-90-review-leftovers` (403 from the container).
- **Session 2026-12-05, branch `claude/ch01-voice-reedit`:** Chapter 1 voice
  re-edit (Decision 91), amended with every gate passing; pages 10 and 15 run
  short before dated boxes (advisory). Delete the branch once merged.
- Domain move done (Decision 89); Enforce HTTPS ticked by Dan 2026-12-05, http
  now redirects. Dan deleted the seven merged branches 2026-12-05.
- Chapters 1 (Process v2), 2 (v3) and 3 (v4) LOCKED and PUBLISHED; each now
  carries the review's amendments. Chapters 4 to 15 not started.
- Run `python3 git_hygiene.py` before merging and before closing.

## Process v4, adopted 2026-09-30

Seven steps, four sittings for Dan: plan approval, review rulings, fact-check
rulings, sign-off, plus his author pass in Word. Evidence and reasoning are in
`AIOM_Process_v4_Proposal_v1.0.md`; rulings in `AIOM_Workplan_v5.md`. The v4
checklist keeps v3 step LABELS so the tools bind unchanged; see its preamble.

## Next actions, in order

1. **Chapter 4.** Draft at `Drafts/Ch04_The_Playing_Field/00_Stage0_Draft/AIOM_Ch04_draft.html`.
   Next: Dan's author pass (Stage 6): run `copyedit_export.py`, check the
   unedited round trip at zero, send him the .docx. Fact-check flag from S-13:
   whether OpenAI also withdrew the chat-model cut on Oct 29. Four sources remain snippet-only (Fortune pause, OpenAI
   release notes, OpenAI usage-limits help article, Salesforce newsroom).
   Paywalled for Dan: The Information (margins); SemiAnalysis (Oct 2026).

**Decision 84 (2026-10-11): every decision goes to Dan as logic gates**, one at a
time, options A, B and C, one recommended. Rule and format: CLAUDE.md section 5.

## Waiting on Dan

- **Stray branch `claude/dazzling-franklin-1v5arn`** (3 commits, 2026-10-12): a
  parallel Ch3 session that imported the author pass and built fact-check
  packages. Superseded by the locked chapter on `main`; nothing in it is
  needed. Dan decides whether to delete it (403 from the container).
- Not needed yet: Decision 28 (Northmoor properties G, H, I; gates Chapters 9,
  12, 13) and which Northmoor CSVs are student inputs versus worked exhibits
  (Part III build).

## Closed by Process v4

- Old H1, the frequency sweep: Decision 78 and `freqsweep.py`.
- Old H4, the copy-edit row of the re-run matrix: Decision 75 moves the large
  edit before the fact check, and after it only the mechanical checks re-run.

## Fix-between-chapters list (Decision 79)

Chapter 4 is in flight: add here, one line each, and fix only what blocks.

- **`git_hygiene.py` crashes printing a delete hint** when its merged list holds
  only the bare `origin` ref (IndexError after the filter). Report above it is
  right; filter `origin` and `origin/HEAD` too.
- **`typographic_quotes.py` curls the apostrophe after `</span>` as an OPENING
  quote** ("OpenAI‘s"): found on Ch4, eight cases, fixed by hand. The span.nb
  rule again; add a control.
- **Two adjacent `<cite>` elements break print gate 8 and drop a footnote**
  (marks read as "67"; 27 expected, 23 rendered). Ch4 worked around it by
  moving one cite per pair. Merge adjacent calls or document the rule.
- **A tall unsplittable dated box right after a footnoted one pushes the first
  box's note to the next page** (Ch4 4.4, gate 8 caught it). Fixed in the text
  by reordering; WeasyPrint footnote rollback suspected. Worth a print control.
- **The page-fill advisory missed Ch4 p7** (about 170pt short before Figure
  4.1); same defect as the Ch3 entry below.

- **`git_hygiene.py` crashes when only `origin` is listed as merged** (found
  2026-12-05): the remote's HEAD ref is read as a branch named `origin`, and
  the delete hint then indexes past the split. The sweep above the crash is
  correct. Skip symbolic refs and guard the hint.

- **No web gate sees a sidenote spilling out of a table cell.** Ch3 Table 3.1's
  notes 17 to 20 floated across the next columns at 1420px and up, live until
  Dan saw it (fixed 2026-10-22 in AIOM_web.css section 9). Add a gate with a
  negative control: every `td .note` box inside its cell at every width.

- **voicecheck bans contractions inside quotations; CLAUDE.md section 2 says they
  are permitted in case dialogue.** Found 2026-10-19 (Amazon box, Ch2); Dan ruled
  reported speech. Align the rule and the tool.
- **claimcheck's normalizer turns markup into a space**, so a REQUIRED string with
  a possessive or comma right after a `.nb` name never matches ("Tinder 's").
  Found 2026-10-19; worked around by shortening the ledger line.
- **`registry.py --check` compares a panel's NAME only, never its statement.**
  That is how Chapter 2's THM-004 panel locked while not rendering the
  registry. Add a statement check (antecedents and consequent against the
  bundle) between chapters; highest value on this list.

- **Single-file review packages (Dan, 2026-10-06).** Every external review (content
  or fact check) ships as ONE markdown file: instructions, output format, all material
  between BEGIN/END markers. Ch3's was hand-assembled; write `review_package.py` so
  every chapter's package is generated the same way.

- **voicecheck read "Part I’s" as a contraction** (fixed 2026-10-17 under the blocking exception, Ch3 V2-A2). Add the case to a voicecheck control.
- **web_gates_selftest snapshot control** expects a reopened chapter not to be materialized; snapshot.py serves its last lock by design. Derive the expected set from lock_commit, not current Stage 9 (Ch3 G2, 2026-10-17).
- **chapter_check preview now leads with the locked chapters before it** (fixed 2026-10-17 under the blocking exception: W9 failed Ch3, which has no theorem panel). **Gate 1 skips whitespace** (same day, a hanging space after an inline span). Add controls for both.
- **`place.py` read a wrapped callout term interleaved** (fixed 2026-10-14
  under the blocking exception; Ch3 P1). Add a negative control for it.
- **The build's page-fill advisory missed pages 7 and 13** of Ch3 (256 and
  266pt unused); it reported only page 15. Measure fill from body text bottom.
- **The "Craft section" slot label has no top margin** (base .slot-label);
  it sits close under the paragraph before it. Design system, every chapter.
- **`claimcheck.normalize` turns every tag into a space** (found 2026-10-13), so
  "<span class=nb>OpenAI</span>." reads "OpenAI ." and a REQUIRED string cannot
  end on an .nb word plus period (FC3-A12 recorded without it). The span.nb rule.
- **`factcheck_packet.py` skips citations inside tables** (found 2026-10-13):
  Ch3 Table 3.1's three cited cells were missing from the packet; added by hand
  in `build_packages.py`.
- **`prose_extract.py` drops tables** (found 2026-10-06): Ch3 Table 3.1 never reached
  the second-model reviewer, who then reported it empty (S-2). Patched into the Ch3
  package by hand; fix the extractor and check the Ch1 exemplar for the same loss.

- Manual page reads are stale for Chapter 1 (since 2026-08-14) and Chapter 2
  (since the 2026-10-01 THM-004 amendment; its panel page WAS read).
- `voicecheck.py` Part 5 rule 1 proxy counts fronted adverbials; do not quote it.
- `place.py` leaves a `.bak` beside the chapter; delete it after every run.
- Gate 4 does not guard the theorem callout; gaps G-I and G-II still open.
- `reopen.py` resets by position, not by the re-run matrix; check what it clears.
- Any new extractor over chapter HTML handles `span.nb` before the generic tag
  rule (the phantom-space defect, found in three tools).

## Operational reminders

- **Chromium for W6, W15, W16: `playwright install` is blocked (403).** Symlink
  `/usr/bin/google-chrome` to `/opt/pw-browsers/chromium-system/chrome-linux/chrome`;
  web_build's glob finds it.
- **Remote branch deletion fails from the container (HTTP 403), every time.**
  Do not retry. Delete the local branch, give Dan the one-liner, then
  `git fetch --prune`.
- A local `main` can be stale in a way `origin/main` checks miss. Check
  `git branch -r --contains main` before resetting it.
- WebSearch works; WebFetch and curl do not reach source hosts.
- Dates in records come from the commit clock, not from memory.
- Read CI on the current head, not the topmost completed run.
- A locked chapter changes only through `amend.py`.
