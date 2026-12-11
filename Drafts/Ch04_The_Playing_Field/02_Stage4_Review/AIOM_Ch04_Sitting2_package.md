# Chapter 4: Sitting 2 package

The second-model review (`AIOM_Ch04_Review_secondmodel_review.md`, 30 findings)
was read against the chapter on 2026-12-11. All 30 quotes match the text
exactly. Claude's recommendation is given for each finding; **Dan rules every
finding**. Findings are grouped, one gate per group, and any item can be pulled
("A, but not S-17"). Every ruling is applied in one commit, then every
mechanical check, the print gates and the frequency sweep re-run.

**Length.** The draft is 7,072 words against a band of 6,000 to 7,500. Groups 1
to 3 add material; Group 4 cuts about 450 words. The net should land near 7,300.

---

## Group 1. The economics must be right (S-11, S-12, S-3, S-21, S-8)

**The problem.** Three passages are wrong as economics, not as style.
- **S-11 (high).** "The whole plan can turn unprofitable without the average
  subscriber changing anything" is false: the average is the weighted mean, and
  it moves from 210 to 330 units when the heavy tenth doubles. The summary's
  "profitable on the average subscriber and still lose money on the plan" is
  impossible at a constant unit cost. Discussion question 2 inherits the error.
- **S-12 (medium).** "Profit" in the model is revenue less serving cost only. An
  MBA reader will read it as the bottom line.
- **S-3 (high).** "Metered pricing" covers both a token-counted allowance inside
  a flat price and a charge that rises with use. Only the second moves cost to
  the buyer's invoice; the first moves it to what the buyer can get for the same
  price. The chapter's own opening case is the first kind.
- **S-21 (medium).** The rate-limit and usage-cap definitions differ only by
  window length, and "both convert an open obligation into a bounded one"
  claims more than a soft limit does.
- **S-8 (high).** The worked problems assume, without saying so, that the
  provider can measure and enforce per-user use, and they infer a capacity
  shortage from monthly shares.

**Recommendation: accept all five.**
1. "Most subscribers" for unchanged behavior; "average" only for the weighted
   mean. Rewrite the 4.2 opening, the worked example's closing sentences, the
   summary line and question 2 (hold price and unit cost fixed; ask about margin
   now and after a stated rise in heavy use).
2. Call the model's result **contribution after serving cost**, define it once
   beside the inputs, and use it in Tables, steps and problems.
3. Split the instrument into a **measured allowance** (what a flat price buys,
   counted in units) and a **usage charge** (what the invoice adds per unit).
   Reclassify the December change as a measured allowance; the Enterprise box
   stays a usage charge. Key terms gain both.
4. Define each limit by its unit, window and what happens at the threshold; say
   a cap bounds serving cost only when it is enforced as a hard stop.
5. Stipulate measurement and differentiation in P1 and P2 ("the provider can
   see and enforce each subscriber's use"), and give P2 a separate peak-hour
   observation for the capacity condition, which any mix of users can cause.

---

## Group 2. One method for conditions (S-2, S-6, S-20, S-24)

**The problem.** The theorem is one joint conditional, but the prose, Table 4.1
and craft step 4 tie instruments to single conditions, and not consistently:
limits rest on "pressure and measurement" in 4.3, on (i) and (ii) in the table,
and on measurement again in step 4 (S-2). The count of instruments in the
opening case is four in two places and five in the table; the disputed one is
Ultrafast, which the case shows as faster service but not as precedence over
other work (S-6). Priority and allocation are two different decisions about one
bottleneck and are run together (S-20, S-24).

**Recommendation: accept all four.**
1. One sentence after the panel: the theorem holds when all four conditions
   hold; to analyze one instrument, the chapter names its **business reason**
   (conditions i and ii) and its **operating prerequisite** (iii for meters,
   tiers and limits; iv for priority and allocation). Use exactly that mapping
   in 4.3, Table 4.1, step 4 and the problem answers.
2. Ultrafast becomes **differentiated access** (a faster service sold with the
   top plan), with a note that it may also be priority, which the case does not
   establish. The opening, Table 4.1, step 5 and summary then agree: the case
   shows four of the five instruments, and priority is shown in the API box.
3. One short peak-hour example in 4.3: requests already admitted wait in a
   queue, and new subscribers can still sign up. Priority decides which waiting
   requests go first; allocation decides who is admitted at all.

---

## Group 3. Assessment and promises (S-1, S-10, S-9, S-7)

**The problem.** P3 tests recognition only: no distribution, no costs, and one
category per feature (S-1). Nothing asks which instrument a buyer could
contract against, which the plan promised (S-10). The summary names the
quantities without the lesson they prove, and four useful terms are missing
from Key terms (S-9). Chapter 1 promised to explain raising the price of an
existing plan and charging above an allowance; the chapter shows a new tier
instead (S-7).

**Recommendation: accept all four.**
1. P3 gets constructed inputs (price, unit cost, a five-band distribution, a
   peak-hour observation) and keeps the Anthropic plan menu as its unworked
   dated episode. The student runs all five steps, may mark a feature as two
   instruments or as unknown, and does not rank. This is the full Assessment 5.
2. Question 1 gains one clause: which observable limit change the buyer would
   want addressed in the agreement, and why. Clause design stays in Chapter 14.
3. The summary recalls the lesson: the loss-making share stayed at one in ten
   while the plan went from a $9 margin to a $3 loss. Key terms restore usage
   distribution, service tier, usage allowance and priority processing,
   alongside Group 1's measured allowance and usage charge (net about four new
   entries once overlaps merge).
4. A short generic comparison in 4.4 of the three things a provider can do to
   an existing bargain: reprice the same plan, offer a different tier, or charge
   for units beyond an included allowance, with what each changes.

---

## Group 4. Scope, cuts and handoffs (S-4, S-22, S-28, S-26, S-27, S-23, S-29)

**The problem.** The craft section promises a forecast ("which change is
coming"), and 4.5 runs to three paragraphs of buyer remedies that belong to
Chapters 7 and 14 (S-4). The last paragraph of 4.3 ("The theorem therefore
explains rather than predicts") repeats the paragraph before it and carries the
one moral aside in the chapter, "a greedy or careless vendor" (S-22, S-28). The
scope exclusions read as a disclaimer (S-26). 4.5 ends on a cross-reference
(S-27) and promises the buyer "can count it too" without naming what it counts
(S-23). The craft section names its artifact before its problem (S-29).

**Recommendation: accept all seven.** This group is the length budget: about
450 words come out.
1. The craft introduction ends on the terms the model explains, not on a
   forecast.
2. 4.5 becomes one paragraph with the three buyer questions and forward
   references to Chapters 7, 8, 11 and 14, ending on what a buyer's own record
   of tokens, requests or completed tasks would let it see.
3. Cut the last paragraph of 4.3, the moral aside with it. The October reversal
   carries the distinction between economic grounds and a provider's choice.
4. Merge the scope exclusions into one sentence.
5. Open the craft section on the question (does a fixed price cover the use the
   provider must serve) and name the model after it.

---

## Group 5. The opening case (S-13, S-14, S-30)

**The problem.** The September paragraph mixes the reopening date, the date the
cuts were due and the date one was cancelled, so a reader cannot tell what was
lost and what stayed a proposal; it also says the cut "fell on the agent tools
rather than on ordinary chat" and then gives a chat cut (S-13). "Exactly where
serving that subscriber cost the most" and the competitive-position line in 4.3
claim more than the sources show (S-14). "It moved it to a different
instrument" gives the October reversal causal force over December (S-30).

**Recommendation: accept all three.**
1. Separate what was announced on September 29, when each cut was due (both
   from October 30), and what was withdrawn on October 29 (the agent-tool cut on
   the $200 plan). Drop "rather than on ordinary chat". Note for the fact check:
   whether the chat-message cut was also withdrawn is not stated in the sources
   read; the chapter will say only what they show.
2. "More demanding models and complex tasks draw down the allowance faster,"
   with the cost link stated as the likely reason, not a verified match. In 4.3,
   tie the reversal to the reason the provider gave (subscriber feedback);
   competition and retention become reasons a provider might reconsider, stated
   generally.
3. A plain transition into December.

---

## Group 6. Dated boxes say what each fact shows (S-15, S-16, S-17, S-18, S-19, S-25, S-5)

**The problem.** Each box opens on its function but leaves some clusters
uninterpreted: the S-1 box's revenue and loss figures carry an implied causal
link it never states (S-15) and lead with the document's status rather than the
serving-cost claim (S-25); the usage box treats three different measures as one
(S-16); the Enterprise box says "everything" is metered (S-17); the API box runs
through renames and phaseouts without saying what the premium buys (S-18); the
Salesforce box ends on alignment instead of on eligibility, counting and
commitment (S-19). Section 4.4 also shows the tier menu only inside Table 4.1
(S-5).

**Recommendation: accept all seven, with S-5 narrowed.**
1. S-1 box leads with the serving-cost claim; the quarterly figures are scoped
   to company-level results with no causal link implied.
2. Usage box: one interpretive sentence per source; Cursor named as the closest
   analogue; Ramp's denominator (spend per employee across businesses) named on
   first mention.
3. Enterprise box: "billable usage is charged separately at API rates."
4. API box: what the premium buys (speed, not more requests), what the shared
   limits still govern, how deferred processing trades time for price; request
   level choice scoped to Fast.
5. Salesforce box: one sentence translating the terms into eligibility
   (escalation), counting (the ten-minute window) and commitment (the 1,000
   minimum).
6. **S-5, narrowed:** add the $100, $200 and $500 tiers to Table 4.1 and a one
   sentence interpretive callback each for tiers, limits and allocation in 4.4.
   No new dated boxes, for length; the opening case already carries the dates.

---

## Gates, in order

1. Group 1, the economics
2. Group 2, one method for conditions
3. Group 3, assessment and promises
4. Group 4, scope, cuts and handoffs
5. Group 5, the opening case
6. Group 6, dated boxes

Rulings are recorded one line per finding in the checklist, then applied in one
commit.
