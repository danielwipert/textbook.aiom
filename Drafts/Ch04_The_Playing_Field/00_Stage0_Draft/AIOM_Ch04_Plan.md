# Chapter 4 plan, version 1: The Playing Field

Process v4, step 1 (Decision 77), for Dan's sitting 1: approve, or redirect.
Drafted 2026-12-08 on branch `claude/ch04-plan`. Research cut-off for this plan:
2026-12-08. Every source below carries what was actually read, per CLAUDE.md
section 5 ("write a scope claim from what was done").

## The chapter in one line

A provider of AI carries a cost that moves with how much its customers use, and
often collects revenue that does not. Meters, tiers, limits, priority and
allocation follow from that mismatch as economics, not as vendor pathology.
Competency C5. Anchor theorem THM-007 (certified). Opens Part II.

## What changed since the Consolidated Spec was written

1. **The spec's opening case is spent.** Chapter 1 already tells Altman's Pro
   admission (January 2025), Cursor, Copilot's two acts and the Claude Code weekly
   limits. Chapter 4 may point back to each in a sentence; it does not retell them.
2. **The spec claims more than the theorem.** Spec 4.3 says a rational provider
   adopts the mechanisms "in an order predictable from cost and reversibility".
   THM-007's own exclusions say it "does not prefer any one mechanism" and "does
   not describe, predict or characterise any actual provider's pricing". Outcome
   pricing is also not in the theorem's list of mechanisms. Both go to Dan as
   gates (below). Rule 4a: the prose bends, the registry does not.
3. **The market moved a long way in 2026, and much of it is now on the record in
   primary documents**: Anthropic's S-1 (filed 2026-10-26, amended 2026-11-02),
   OpenAI's release notes, Cursor's own usage data, Salesforce's outcome pricing.

## Slots

| Slot | Content | Source or object |
|---|---|---|
| 1 Opening case | **"Ninety days of the Pro 200 plan" (September to December 2026), dated.** One week after launching a new model, OpenAI pauses sign-ups to its $200 plan because it "puts the most strain" on its systems (Sept 10); reopens it at half the included usage and adds a $500 plan whose extra is a faster service tier (Sept 29); cancels the cut and doubles the other Pro allowances after backlash (Oct 29); and moves Plus, Pro and Business to one allowance counted in tokens (December). A sequel to Chapter 1's Altman case: the same plan, twenty months on. | S1 to S6 |
| 2 Teaching body | **4.1 The provider's problem** (~1,400 words). Revenue fixed at signature, cost set by customer behavior. Anchored in the provider's own words: Anthropic's S-1 on demand historically exceeding compute, on agentic sessions consuming "significantly more compute per user interaction", and on having "changed, and may in the future change, usage limits". Mirror of Chapter 1. **4.2 The usage distribution problem** (~1,500). Figure 4.1 (skewed usage against a flat revenue line). Why the mean subscriber can be profitable while the top tail consumes the pool. Real shape: Cursor's top 10% used 64% of tokens in 28 days; Bain's top 5% of users often out-consume the other 95%; Ramp's median versus top 1% spend per employee. Fully worked example on a stylized distribution (Decision 5). **4.3 What the economics supports** (~1,300). THM-007 panel, set as a structured conditional (rule 6): four antecedents, each given a plain-English twin. Each mechanism derived from the antecedent that makes it available. **4.4 The mechanism menu, evidenced** (~1,600). One dated box per mechanism: meters (OpenAI's token allowance; Anthropic Enterprise seat plus usage at API rates), tiers (Pro 100/200/500), limits (the Pro 200 cut and its reversal), priority (OpenAI Batch, Flex, Fast, Reserved; Google Batch, Flex, Priority), allocation (the sign-up pause). Then one further dated box, **outcome pricing** (Salesforce's $2 per resolution, vendor-defined), marked in the prose as going beyond THM-007's list (ruling 3). Chapter 1's four instruments are named and paid here. **4.5 The buyer implications** (~400). One paragraph, three seeds deferred to Chapters 7, 8 and 14 (spec text, kept). | S7 to S17; THM-007; LEM-008, LEM-012 by ID |
| 3 Craft section | **The stylized provider model**, five steps (spec, kept): break-even consumption x* = p/c; the unprofitable fraction; expected profit per subscriber and per 10,000; which mechanisms the shape of the loss makes available, each tied to the THM-007 condition behind it, with no order claimed (ruling 2); map one dated episode onto it. Worked on a generic distribution (Decision 5). | Constructed, labelled |
| 4 Summary | The provider's problem; the distribution problem quantified; the mechanisms derived from THM-007's conditions; each grounded in a dated box; the three seeds | none |
| 5 Key terms | Provider cost exposure; break-even consumption; unprofitable subscriber fraction; usage distribution; service tier; priority processing; usage allowance; outcome pricing (if gate 3 keeps it). Check against `AIOM_Inherited_Vocabulary.md` before drafting | Inherited vocabulary |
| 6 Questions and problems | Discussion: why a provider might cancel a limit the economics supports (the Oct 29 reversal); which mechanism a buyer can contract against; the provider's definition of a "resolution". Problems: **P1 worked** stylized model; **P2 completion** model with steps 4 and 5 open; **P3** map a dated episode not used in the chapter. Interleaving: one question each reaching back to Chapters 1 and 2. | Cases per gate 1 |

**Length:** 6,000 to 7,500 words (Decision 82). One figure (4.1), one table (the
tier menu), five dated boxes plus the opening case.

**Continuity promises this chapter pays:** Ch1 to Ch4, "Chapter 4 examines these
instruments in detail" (raise the price, charge above an allowance, redefine the
allowance in tokens or credits, cap consumption). Paid by 4.4.

**Promises it makes:** meters are duplicable (Ch8); mechanisms are contract-able
(Ch7, Ch14); outcomes as the billable unit (Ch14, and a Ch6 question); the limit
cut as a constraint scenario (Ch11).

**Registry objects, all certified in the pinned manifest (dag.aiom `9d7ee50`):**
THM-007 rendered as the one panel. Cited by ID in prose: LEM-008, LEM-012,
PROP-014, PROP-132. Not used: LEM-013, remapped to Chapter 5 or 7 (ruling 4).
THM-001 ("AI Pricing Tends Toward Metered or Constrained Access") is uncertified
and stays out.

## Sources, one per intended claim

Grades use the case bank scale (A primary or top-tier press, B trade, C pointer
only). "Read" means Claude opened the page; "snippet" means search results only,
which stays below A until read at drafting.

| ID | Claim it carries | Source | Status |
|---|---|---|---|
| S1 | Sept 10 pause of Pro $200 sign-ups; "most strain" | TechCrunch 2026-09-10; Fortune 2026-09-11; Sottiaux on X 2026-09-10; OpenAI help doc | A, snippet |
| S2 | Sept 29: Pro 200 reopened at lower allowance; Pro 500 with a faster service tier | OpenAI ChatGPT release notes 2026-09-29; The New Stack 2026-09-29 | A, snippet |
| S3 | Oct 29: cut cancelled, Pro 100/500 doubled | OpenAI release notes 2026-10-29; Sottiaux on X | A, snippet |
| S4 | Backlash as the stated reason | Sottiaux on X ("We heard your kind feedback") via coverage | B, snippet; primary post to read |
| S5 | December: one token-counted allowance across ChatGPT and Codex | OpenAI Help Center, "Understanding ChatGPT and Codex usage limits" (updated 2026-11-02); TechRepublic 2026-11-02 | A, snippet |
| S6 | Ch1 link: Pro launched Dec 2024; Altman's loss admission | Already verified in Ch1 register (`altman-2025-pro`) | A, verified |
| S7 | Provider cost exposure in the provider's words | Anthropic S-1/A, SEC EDGAR, 2026-11-02, risk factors | **A, read** (WebFetch, two passages quoted) |
| S8 | Compute 58% of Anthropic revenue in Q3 2026 | Anthropic S-1/A financial tables; Fortune 2026-11-02 | A, snippet; table to read |
| S9 | Top 10% of Cursor users, 64% of tokens, 28 days | Cursor Insights, 2026-09-01 | **A, read** |
| S10 | Top 5% of users often out-consume the other 95% | Bain & Company, 2026-06-10 | **A, read** |
| S11 | AI spend per employee: median $16.22, top 1% from $4,467 (Oct 2026) | Ramp AI Index, updated 2026-12-01 | **A, read** (sample size not stated: say so) |
| S12 | Anthropic Enterprise: $20 seat plus usage at API rates | claude.com/pricing | A, snippet; change date to confirm |
| S13 | OpenAI tiers: Batch, Flex, Fast (renamed from Priority 2026-07-30), Scale, Reserved | openai.com/api/pricing, /api-fast-mode, /api-reserved-tier | A, snippet |
| S14 | Google tiers: Batch, Flex, Priority; scheduled price doublings | ai.google.dev Gemini API pricing | A, snippet |
| S15 | Salesforce $2 per resolution; vendor defines "resolved" | Salesforce newsroom (GA July 2026); CIO.com 2026-06-25 | A, snippet |
| S16 | Fin $0.99 per outcome; Zendesk verified resolutions | Vendor pricing pages | A, to read |
| S17 | Outcome vendors consolidating: Salesforce closes Fin (Intercom) deal | Salesforce press release 2026-09-10 | A, snippet |

**For Dan to pull (paywalled, never dropped for being paywalled):** The
Information on OpenAI and Anthropic gross margins against target (2026-01-22
and later); SemiAnalysis, October 2026, estimating that Anthropic subscriptions
are about 10% of revenue but over 40% of inference compute. Until read, both
are Grade C and the chapter does not rest on them.

**Cut before drafting, for want of a source:** any sentence on how often
providers adopt a mechanism, or in what order (Decision 78).

## Rulings at sitting 1, 2026-12-08 (all A; Decision 92)

1. Opening case: OpenAI's Pro 200 plan, September to December 2026.
2. No adoption order. Each mechanism is tied to the THM-007 condition that
   makes it available; craft step 4 reworded to match.
3. Outcome pricing: one dated box after the five mechanisms, marked as beyond
   THM-007's list.
4. LEM-013 moves to Chapter 5 or 7, chosen at that chapter's plan.

Plan approval as a whole: pending Dan.
