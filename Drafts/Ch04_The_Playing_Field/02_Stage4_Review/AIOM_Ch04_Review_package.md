# Review package: Chapter 4, "The Playing Field"

This is ONE self-contained file. Everything you need is inside it: your
instructions, the required output format, and all the material to review. Do not
ask for other files. Read the whole file before you begin.

---

## PART 1. Your task

You are reviewing one chapter of an academic textbook for business graduate
students, titled *AI Operations Management*. Chapter 4 opens Part II, the science
layer. It looks at AI from the provider's side: why a provider selling a flat
price against a cost that moves with use has an economic basis for meters, plan
tiers, limits, priority and allocation.

This file contains three documents, each between clear BEGIN and END markers in
Part 3 below:

- **Document 1: Chapter 4, the text under review.**
- **Document 2: the reference extract.** What the chapter is meant to do (its
  structure entry, its competency and assessment, its approved plan with the
  author's rulings), the author's style governance, the seven craft criteria C1
  to C7, and the rules for opening cases and dated boxes.
- **Document 3: Chapter 1 of the same book**, locked and published. It is the
  exemplar the craft standard was measured from. Calibrate against Chapter 1,
  not against how closely Chapter 4 resembles itself.

### Five warnings

1. **Sourcing is out of bounds.** Whether any figure or fact is true is checked
   separately, later, against the sources. You may still flag a sentence that
   makes an empirical claim with no visible support.
2. **The theorem panel is fixed.** Theorem 3 (THM-007) renders a formal statement
   from the book's registry and may not be reworded. Judge the prose around it.
3. **Some choices are ruled, not open.** The author ruled that the chapter does
   NOT rank the instruments or predict the order in which providers adopt them;
   do not recommend adding a ranking. Outcome pricing is deliberately placed
   after the theorem's list and marked as going beyond it. The worked figures in
   Section 4.2, Figure 4.1, Table 4.2 and the problems are constructed and
   labelled as such.
4. **Dated boxes are deliberate.** Perishable reporting (company names, dates,
   figures) is kept in the opening case and in dated boxes so that the body prose
   stays timeless. Judge whether each box earns its place and follows the rules
   in Document 2, section 6, not whether the body should carry its facts.
5. **"No findings" is not an answer.** A review that says the chapter meets the
   criteria with no findings will be discarded as confirmatory.

### How to review

Review in three separate sections. In every section, do not report whether
something is met. Quote the WEAKEST evidence, say precisely what is wrong, and
say whether it is a defect, a deliberate choice serving something else, or noise.

**Section A, structure.** Does every slot serve the chapter's stated purpose?
Is competency C5 DELIVERED, meaning a reader could perform assessment 5 after
this chapter, unaided, on a provider episode the book has not worked? Does each
dated box show its function, or only sit beside it? Does the chapter front-run
anything a later chapter is meant to develop (the buyer's response belongs to
Chapters 7, 8, 11 and 14)? Does anything in the plan go missing, and does
anything appear that the plan does not call for?

**Section B, teaching.** Where would a sceptical, busy MBA-level reader stall,
lose the thread, or stop believing the argument? Judge clarity, pacing,
cognitive load, example fitness, and transitions. Judge the opening case and the
dated boxes against Document 2, section 6: does every cluster of facts say what
it shows, and are the stakes clear by the end of the second paragraph? Name the
single paragraph you would cut first and the single place most in need of a
concrete example.

**Section C, voice and craft.** One finding per criterion, C1 to C7, quoting the
weakest passage by section and the strongest, so your calibration is visible.
Then one finding on the narrative overlay (Document 2, section 4): quote the
flourish that most fails its practical test, and the one that best passes it.

---

## PART 2. Required output format

Reply in Markdown, using exactly this structure and nothing else. No preamble.

```
# Second-model review: Chapter 4

## Section A: Structure
## Section B: Teaching
## Section C: Voice and craft

## Findings

| ID | Sec | Where (section heading) | Quote (exact, under 30 words) | What is wrong | Type | Severity | Suggested fix |
|---|---|---|---|---|---|---|---|
| S-1 | A | ... | "..." | ... | defect | high | ... |

## Fix first
1. S-n: one line on why
2. S-n: ...
3. S-n: ...
```

Rules for the table:

- **ID**: S-1, S-2, and so on, numbered across all three sections.
- **Sec**: A, B or C. For Section C, start the "What is wrong" cell with the
  criterion (C1 to C7, or "Overlay"). Give every criterion at least one row.
- **Quote**: copied exactly from Document 1, so the author can find it.
- **Type**: one of `defect`, `deliberate`, `noise`.
- **Severity**: one of `high`, `medium`, `low`.
- Under each Section heading, write at most five sentences of overall judgment.
  The findings themselves go only in the table.
- Do not use em dashes or en dashes anywhere in your reply.

---

## PART 3. The material

<<<<< BEGIN DOCUMENT 1: CHAPTER 4, UNDER REVIEW >>>>>

Part II · The Science

# The Playing Field

## [OPENING CASE]

## Ninety days of the two-hundred-dollar plan

*Dated: September to December 2026. Assembled from OpenAI’s release notes and help pages and from contemporaneous reporting, read December 2026.*

In the second week of September 2026, OpenAI stopped selling its most expensive subscription, because the people who already had it were using too much of it. The plan cost two hundred dollars a month and offered twenty times the usage of the twenty-dollar Plus plan. On September 3, the company had released a new model called Astra. Six days later, the OpenAI product executive Thibault Sottiaux wrote that “Demand for Astra is really unprecedented.” He warned that the company “might have to pause new Pro subscriptions for a bit if this continues.” On September 10 it did, explaining that the two-hundred-dollar plan put the most strain on its systems. For a business, it was an odd problem to have: a product used so heavily that selling more of it had become the risk.

The pause was narrow, and the narrowness showed what was scarce. Existing subscribers kept their plans, and the cheaper plans and the developer API stayed on sale. “Priority will always be to keep excellent service for existing users,” Sottiaux wrote. “We wanted to take the smallest step that allows us to continue giving the broadest access possible.” OpenAI was not short of customers. It was short of computing capacity, and it was rationing that capacity by choosing who could buy the plan that consumed the most of it. Over the next ninety days it would adjust the plan in four more ways, and the price would never move. That is Chapter 1’s problem seen from the other side of the counter: a fixed price sitting on top of a cost that moves with use.

The plan came back on September 29, at the same price and with less inside it. The cut fell on the agent tools rather than on ordinary chat. From October 30, the usage included for ChatGPT Work and Codex would fall from twenty times the Plus allowance to ten times. The weekly allowance of messages to the most capable chat model fell from 200 to 100. The same day, OpenAI introduced a five-hundred-dollar plan with the highest included usage of any of its subscriptions. It was the only Pro plan with Ultrafast, a faster service tier for Astra.

In one announcement the company had done three things: capped what the middle plan covered, offered its heaviest users a plan priced for them, and started selling speed as a separate good. Existing subscribers kept their old limits through October 29 and were promised a one-time credit. Sottiaux argued that developers would “still get more work done than if you were on the Pro $200 subscription one month ago.”

Subscribers were not persuaded. On October 29, one day before the reduction was due, OpenAI cancelled it. The company doubled the agent allowance on its one-hundred-dollar and five-hundred-dollar plans and restored the two-hundred-dollar plan to its earlier level. Sottiaux wrote that the company had heard its subscribers’ feedback and would not reduce the plan’s limits. The capacity shortage that started the episode had given the provider a reason to cut. The provider withdrew the cut anyway. An instrument a provider has reason to use is not one it is obliged to use.

The retreat did not end the adjustment. It moved it to a different instrument. OpenAI’s help pages announced that from December, Plus, Pro and Business subscribers would draw on a single allowance shared across ChatGPT and Codex. The allowance would be counted in tokens, with more demanding models and more complex tasks consuming a greater share of it. Quick conversations with the fastest model would not count. The company did not say how large the new allowance would be. Counting in tokens meant counting in the unit in which the provider’s own work is measured. A subscriber’s allowance would now run down fastest exactly where serving that subscriber cost the most.

Across the ninety days the price never moved, and nearly everything around it did: who could buy the plan, how much it included, which faster service sat beside it, and the unit in which use was counted. Chapter 1 met the same plan in January 2025, when OpenAI’s chief executive said the company was losing money on it because subscribers used it more than the price had assumed. Twenty months later the provider was still fitting the plan to the demand for it. The episode contains every instrument this chapter examines, and one withdrawal. Both need explaining: why providers reach for these instruments, and why reaching for them is never automatic.

### 4.1 The provider’s problem

A provider of AI spends money every time a customer uses its service. Each request runs on processors the provider has bought or rented, draws electricity, occupies memory and moves data across a network. Chapter 1 called each such use a consumption event and examined it from the buyer’s seat. The same event looks different from the provider’s side. For the buyer, it is a piece of work completed. For the provider, it is a cost incurred.

Conventional software did not force this distinction, because once a software company has written its product, serving one more user costs it very little. A spreadsheet program does not become more expensive to supply because its owner opens it ten times a day instead of once. That near-zero cost of additional use is what made the flat subscription a natural price for software. The seller could charge for access and ignore how much access was used, because use cost the seller almost nothing.

AI breaks that arrangement. If each request costs the provider about the same to serve, a subscriber who sends ten times as many requests imposes ten times the cost. A subscriber who runs a long task imposes the cost of every step in it. Under a flat subscription, the provider fixes its revenue when the customer signs. The provider’s cost is then set by what the customer does afterward, which the provider does not control. What looks from the buyer’s seat like a purchase looks from the provider’s seat like an open obligation of unknown size.

The registry states the condition in its own terms. A fixed buyer price can hide variable underlying service cost (PROP-014). The hiding runs in both directions. The buyer sees a fixed charge and reasonably concludes that use is free at the margin. The provider sees the same charge and knows that use is not free at all. Chapter 1’s meter relocation described the buyer’s half of this picture: the meter never disappears, it moves to the provider’s side of the contract. This chapter describes what the provider does with the meter it holds.

A second constraint sits beside cost. A provider can serve only as much demand as its computing capacity allows at any moment. Where capacity is bought in large blocks and in advance, it cannot be expanded overnight when a popular model launches. When demand exceeds capacity, not every request can be served at once (PROP-132). The opening case shows the consequence. OpenAI’s stated reason for pausing sales was not the plan’s price. It was the strain the plan’s users placed on a capacity the company could not enlarge quickly enough.

The resulting position has a name. **Provider cost exposure** is the extent to which a provider bears costs that rise and fall with its customers’ use, and with the capacity that use requires, rather than with the revenue those customers have committed. A provider selling metered access at a price above its serving cost carries little exposure: each unit of use brings in more than it costs. A provider selling flat subscriptions carries a great deal, because its revenue stays still while its cost moves.

> **DEFINITION CALLOUT · Provider cost exposure**
>
> The extent to which a provider bears costs that vary with its customers’ use, and with the capacity that use requires, rather than with the revenue those customers have committed.

Ongoing exposure of this kind creates pressure to do something about it. The registry’s lemma LEM-008 states the result: a provider carrying ongoing cost to deliver a service is under pressure to recover, reduce, manage, or offset that cost. The lemma is careful about what it does not say. It does not say the provider is losing money, that it will act, or that it will act in any particular way. Pressure is a reason to act, not a decision. That distinction becomes important when the chapter turns to the instruments providers use and to the occasions when they decline to use them.

> **DATED EVIDENCE BOX · Dated: November 2026**
>
> One provider set out its own problem in a document it was legally required to make accurate. Anthropic’s registration statement for its initial public offering had to describe the company’s risks, and the amended statement, filed in November 2026, describes most of the company’s revenue as consumption-based and “metered in tokens.” It reports that “demand for compute has historically exceeded available capacity.” It warns that agentic products involve “sustained inference sessions that consume significantly more compute per user interaction than single-turn API” requests, so that compute costs “could increase disproportionately relative to the associated revenue.” It also states plainly: “We have also changed, and may in the future change, usage limits, rate limits, or model and product capabilities.”
>
> The same filing reported revenue of about $17 billion for the third quarter of 2026. Operating expenses rose from $10.6 billion in the second quarter to $17.5 billion in the third, and the company moved from an operating profit of $974 million to an operating loss of $567 million.

The filing matters less for its figures than for its sentences. A provider has told its prospective investors, in a document it is legally responsible for, three things. Its costs move with how its customers use the product. Its capacity has run short. It has changed its limits before and may do so again. Every element of the provider’s problem appears there in the provider’s own words. Agentic work sharpens the problem further. A person typing questions consumes capacity at the speed of a person. An agent working through a task consumes it at the speed of a machine, and a flat price does not change when the work does.

### 4.2 The usage distribution problem

A flat price is set against expected use, and expected use is an average. Averages hide the problem. A provider can be profitable on the average subscriber and still lose money on a minority of subscribers whose use dwarfs everyone else’s. When that minority uses more, the whole plan can turn unprofitable without the average subscriber changing anything.

A gym membership shows the structure. A gym charges every member the same monthly fee. Its costs rise with visits: more members on the floor mean more staff, more equipment wear and more space. If the gym prices the membership on the assumption that most members will visit rarely, those members pay for the few who come every day. The arrangement works because even the most devoted member is limited by the hours in a day and the stamina of a body.

The same logic applies to an AI subscription, up to the point where the analogy stops. An AI subscriber is not limited by stamina. A person can start an agent before leaving the office and let it work all night. A person can run several agents at once. The heaviest subscriber’s use has no natural ceiling, and the provider’s cost follows that use wherever it goes. The question that matters to the provider is therefore not what the average subscriber does. It is what the heaviest subscribers do, and how many of them there are.

Figure 4.1 draws the problem. Each bar shows the monthly cost of serving one subscriber in a band of the subscriber base, from the lightest users to the heaviest. The horizontal line is the subscription price, the same for every band. Every band whose bar stays below the line earns the provider a margin. Every band whose bar rises above it costs the provider money. The heaviest band does not fit on the page.

Two quantities turn the picture into numbers. The first is **break-even consumption**: the amount of use at which the cost of serving a subscriber equals the subscription price. If the price is *p* and each unit of use costs the provider *c*, break-even consumption is *p* / *c*. A subscriber who uses less earns the provider a margin. A subscriber who uses more costs it money. The second quantity is the **unprofitable subscriber fraction**: the share of subscribers whose use exceeds break-even consumption. It tells the provider how much of its subscriber base it is serving at a loss.

[FIGURE 4.1. Drawn figure, not reproduced here.]

**Figure 4.1.** Skewed usage under a flat price. The bars show the monthly cost of serving one subscriber in each band of a stylized subscriber base, with each band’s share of subscribers beneath it. The price is the same for every band. The two lightest bands earn a margin, the three heaviest lose money, and the heaviest band’s bar is broken because it is too tall to draw to scale. Constructed for illustration; the same figures are worked in the craft section.

A small example shows how the two quantities interact with the average. Suppose a subscription costs $30 a month, and each unit of use costs the provider ten cents to serve. Break-even consumption is 300 units. Suppose nine subscribers in ten use 100 units a month, costing $10 each to serve. The tenth uses 1,200 units, costing $120. The average cost of serving a subscriber is $21, so the provider earns $9 a subscriber on average. One subscriber in ten is unprofitable, and that subscriber alone loses the provider $90 a month.

Now suppose the heaviest subscribers adopt a tool that lets them run work in the background, and their use doubles to 2,400 units. Nothing changes for the other nine. The average cost of serving a subscriber rises to $33, and the plan that earned $9 a subscriber now loses $3. The unprofitable subscriber fraction is still one in ten. The size of that tenth’s consumption is what changed. A provider watching only its average subscriber would see a slow drift. A provider watching the distribution would see the cause.

The example is constructed. The shape it assumes is not. Real usage data from the buyer side and the provider side shows the same pattern: a small share of users accounts for most of the consumption.

> **DATED EVIDENCE BOX · Dated: June to December 2026**
>
> Three sets of data, from a provider, a consultancy and a payments company, show the same concentration. In September 2026, Cursor, which sells a subscription coding tool, published its own usage data. Over the preceding 28 days, the top 10 percent of its users had consumed 64 percent of all tokens. Among its most engaged users, 86.6 percent had opened a new agent session while another was still running. In June 2026, Bain & Company reported early data suggesting that the top 5 percent of users in each company “often consume more tokens than the other 95% combined.” Ramp, which processes payments to AI vendors for businesses, reported AI spending per employee for October 2026. The median business spent $16.22 per employee per month. The top 10 percent of businesses began at $361, and the top 1 percent began at $4,467. Ramp did not publish its sample size.

These figures measure different populations, and none of them is a provider’s whole subscriber base. Together they show a consistent shape. Use is concentrated, and the heaviest users in the one provider’s data are running several agents at once. For a provider selling a flat price, that shape is the whole problem. The mean subscriber can be comfortably profitable while the top of the distribution consumes the pool. The provider’s exposure is decided by its heaviest subscribers.

### 4.3 What the economics supports

A provider facing this problem has a short list of responses. It can count use and charge for it. It can offer different plans for different levels of use. It can cap use. It can decide whose requests are served first when not all can be. Each response is available only when certain conditions hold, and the registry states those conditions exactly.

> **THEOREM PANEL · Theorem 3 · THM-007**
>
> *Provider Cost Exposure Supports Metered or Constrained Access Design*
>
> Within the relevant service boundary, if:
>
>   (i) a provider incurs ongoing cost exposure in delivering an AI service;
>
>   (ii) cost-recovery pressure may exist;
>
>   (iii) usage or access can be measured or differentiated; and
>
>   (iv) finite capacity requires allocation under excess demand;
>
> then metered pricing, differentiated access, limits, priority systems, or allocation mechanisms are economically supported mechanisms for recovering, managing, or allocating provider exposure.

Each condition has a plain business meaning. The first says that serving customers keeps costing the provider money, period after period, rather than once at the start. The second says that this cost creates a reason to recover it, the pressure LEM-008 describes. The third says that the provider can tell how much each customer uses, or can tell one kind of customer or request from another. The fourth says that the provider’s capacity can run short, so that someone must decide who is served when demand exceeds it.

The consequence lists five instruments. Each one rests on particular conditions, and reading the theorem that way shows why each instrument exists. The order below follows the conditions, not any sequence in which providers adopt the instruments.

Metered pricing depends on measurement. A provider that can count each customer’s use can convert that count into a charge, or into an allowance that the charge covers. **Metered pricing**, in the registry’s definition, records measured units of use and converts them into charges according to stated rates or rules. Measurement also underlies every other instrument. A provider cannot cap what it cannot count, and it cannot sell a heavier plan to customers it cannot tell apart from lighter ones.

Differentiated access depends on the provider’s ability to tell customers apart. A provider that knows its users fall into bands of consumption can offer a plan for each band and price each plan to the band’s cost. The subscriber who uses ten times as much can be offered a plan that costs more, rather than being carried by everyone else. The registry’s lemma LEM-012 states the general result: where costs must be recovered and usage can be measured or told apart, pricing mechanisms are available to recover, manage, or allocate that exposure.

Limits depend on pressure and measurement together. A limit stops a subscriber’s use from running past a set point, which caps the provider’s cost for that subscriber. The registry distinguishes two forms. A rate limit constrains how many requests can be made within a period, such as five hours. A usage cap constrains the total amount of use within a period, such as a week. Both convert an open obligation into a bounded one.

Priority systems and allocation mechanisms depend on finite capacity. When a provider cannot serve every request at once, someone decides which requests go first. A provider can make that decision by rule, by price or by plan. It can sell faster and more reliable service as a separate product. It can give one plan precedence over another at busy times. In the extreme, it can stop admitting new customers to the plan that loads its systems most, as the opening case shows.

The theorem’s boundaries matter as much as its content. It says that these instruments are economically supported, meaning that the provider has an economic reason to use them. It does not say that any provider will use them, or that it should. It does not rank them, or claim that one comes before another. It does not claim that the instruments are fair, efficient or profitable, or that customers accept them. A provider weighing a limit also weighs the subscribers it might lose, the competitor who has not imposed one, and the reputation it will carry afterward. The opening case’s October reversal is that weighing made visible. The economics supported the reduction. The provider’s customers and its competitive position supported withdrawing it, and the provider withdrew it.

The theorem therefore explains rather than predicts. It tells a reader why meters, plans, caps and queues keep appearing around AI services, and why they are not the invention of a greedy or careless vendor. It does not tell a reader which instrument a given provider will use next month. That restraint is what makes the result reliable. A theorem that predicted provider behavior would be refuted by the first provider that chose differently. A theorem that states when an instrument has an economic basis survives every such choice.

### 4.4 The instruments in the market

Each instrument the theorem names can be found in the market in a recognizable form. The opening case alone contains four of the five. Table 4.1 places each event from the case against the instrument it represents and the condition that made the instrument available.

| Event in the opening case | Instrument | Condition that makes it available |
|---|---|---|
| New sign-ups to the plan that loaded the systems most were paused | Allocation | (iv) Capacity ran short of demand |
| Three plans at three prices, each with a different allowance | Differentiated access | (iii) Customers can be told apart by consumption |
| A faster service tier sold only with the most expensive plan | Priority system | (iv) Capacity is finite, so speed is scarce |
| The allowance in the middle plan was cut, then restored | Limit | (i) and (ii) Ongoing cost and the pressure to recover it |
| One allowance counted in tokens across two products | Metered pricing | (iii) Use can be measured in a common unit |

Table 4.1. The opening case, event by event. Each event is one of the instruments THM-007 names, made available by one of its conditions.

Chapter 1 named four instruments a provider can use when consumption exceeds the assumption built into a flat price. It can raise the subscription price, charge for usage above an allowance, redefine the allowance in tokens or credits, or cap consumption outright. Each belongs to one of the theorem’s categories. A higher price on a heavier plan is differentiated access. A charge above an allowance and an allowance redefined in tokens are both forms of metered pricing. An outright cap is a limit. The table shows that a single provider used most of them within one quarter.

Of the five instruments, metered pricing is the one that moves the variation in cost onto the buyer. Under a flat price, the buyer’s cost is known in advance and the provider carries the variation. Under metered pricing, the variation moves to the buyer. A provider can apply the instrument not only to individual subscribers but to whole companies, by pricing a seat for access and charging separately for everything the seat consumes.

> **DATED EVIDENCE BOX · Dated: December 2026**
>
> One provider now meters a whole company’s use while still charging for its seats. In December 2026, Anthropic’s pricing page described its Enterprise plan as “Seat price + usage at API rates.” Each seat cost twenty dollars a month, billed annually, with a minimum of twenty seats, and the page noted that “Usage cost scales with model and task.” The seat buys access. Everything done with the access is metered separately at the same rates the company charges developers.

Priority systems take a different form for developers than for subscribers. A developer sending requests through an API can choose, request by request, how quickly the provider should serve each one. Slower service costs less, because the provider can run it when capacity is idle. Faster and more reliable service costs more, because it takes precedence over other work. The menu turns the provider’s capacity problem into a set of prices, and it hands the buyer a decision about which work is worth paying to hurry.

> **DATED EVIDENCE BOX · Dated: December 2026**
>
> Two providers sell their capacity at different speeds and prices, chosen request by request. In December 2026, OpenAI’s API pricing documentation listed Standard, Batch, Flex, Fast and Ultrafast processing. Fast mode, renamed from Priority processing on July 30, 2026, was invoked request by request through a parameter named service_tier and billed “at a premium relative to Standard processing rates.” Its rate limits were shared with the other tiers. The same documentation described Flex as winding down and listed a discount for background requests that could wait two or eight hours. Google’s Gemini API pricing page listed Standard, Batch, Flex and Priority processing for its paid models and described Batch as a “50% cost reduction.”

The market has also moved beyond the theorem’s list. THM-007 names five instruments, and every one of them leaves the provider charging for use or for access. A sixth arrangement inverts that relationship. Under **outcome pricing**, the provider charges for a result, such as a resolved customer inquiry, and absorbs the cost of whatever use the result required. The provider takes on the variable cost that the other instruments push toward the buyer. In exchange, the provider defines the unit that is billed.

> **DATED EVIDENCE BOX · Dated: June to July 2026**
>
> Outcome pricing hands the provider the definition of what is billed, and one provider’s terms show how much that definition carries. In June 2026, Salesforce announced a customer-service agent priced at $2 per successful resolution, generally available from July. A company executive told CIO.com that Salesforce would count a resolution as successful when the customer’s question did not need to be escalated to a human. Activity within a ten-minute window on a call counted as a single resolution, however many questions the agent answered, and customers bought resolutions in prepaid packs of at least 1,000.

Outcome pricing removes the buyer’s exposure to consumption and replaces it with exposure to a definition. If the provider’s definition of a resolution matches the buyer’s, the arrangement aligns their interests. If the definitions differ, the buyer pays for outcomes it would not have counted, or fails to pay for outcomes it values. THM-007 makes no claim about this arrangement. The chapter records it because a reader will meet it in the market and should recognize it as a response to the same provider problem, carried one step further than the theorem’s list.

### 4.5 What the buyer can do with this

This chapter has looked at the market from the provider’s seat, the only chapter in the book that does. The view has consequences for the buyer, and the rest of the book develops three of them. First, the provider’s meter can be duplicated. If the provider counts every unit of use, the buyer can count it too, and a buyer that counts its own use is no longer dependent on the provider’s bill to know what it consumed. Chapter 8 builds that record.

Second, instruments that follow predictably from the provider’s economics can be written into a contract. A buyer that knows a limit has an economic basis can negotiate its terms, its notice period and its remedies before signing. Chapter 7 develops the evaluation, and Chapter 14 builds the contract. Chapter 11 shows how a buyer reallocates its work when a provider tightens a limit in the middle of a quarter.

Third, when the billable unit becomes an outcome, the party that defines the outcome holds the leverage. A buyer able to state precisely what counts as a resolution, a completed task or a closed case can contest a provider’s definition, and Chapter 14 equips it to. Under outcome pricing, that ability is the buyer’s leverage.

## [CRAFT SECTION]

## The stylized provider model

The **stylized provider model** is a five-step calculation that shows how a flat price performs against a distribution of use, and which instruments the shape of the result makes available. It needs three inputs: the subscription price, the cost of serving one unit of use, and the share of subscribers at each level of use. A real provider does not publish its distribution, so the model is a tool for reasoning about a provider’s position rather than a forecast of its accounts. Its value to a buyer is that it explains why a provider’s terms change, and which change is coming.

The worked example uses the stylized subscriber base drawn in Figure 4.1. The subscription price is $30 a month. Each unit of use costs the provider ten cents. Table 4.2 sets out the five bands of subscribers. The figures are constructed for illustration.

| Band | Share of subscribers | Units per month | Cost to serve | Margin per subscriber |
|---|---|---|---|---|
| Lightest | 50% | 40 | $4 | $26 |
| Moderate | 30% | 150 | $15 | $15 |
| Heavy | 15% | 400 | $40 | -$10 |
| Very heavy | 4% | 1,200 | $120 | -$90 |
| Heaviest | 1% | 5,000 | $500 | -$470 |

Table 4.2. The stylized subscriber base. Constructed for illustration; the same figures are drawn in Figure 4.1.

Step 1. Compute break-even consumption. Divide the price by the cost of serving one unit. Here, $30 divided by ten cents is 300 units a month. Every subscriber who uses more than 300 units is served at a loss.

Step 2. Compute the unprofitable subscriber fraction. Add the shares of every band above break-even. The heavy, very heavy and heaviest bands all exceed 300 units, so 20 percent of subscribers are unprofitable.

Step 3. Compute the expected profit, per subscriber and per 10,000 subscribers. Weight each band’s cost by its share: 0.50 × $4 + 0.30 × $15 + 0.15 × $40 + 0.04 × $120 + 0.01 × $500 = $22.30. The expected profit is $30 less $22.30, or $7.70 a subscriber, and $77,000 a month for every 10,000 subscribers. The total hides the split. The lightest and moderate bands earn $175,000. The three heavy bands lose $98,000, and the heaviest 1 percent alone lose $47,000.

Step 4. Identify which instruments the shape of the loss makes available, and the condition each one requires. Start with the concentration. The top 5 percent of subscribers account for 44 percent of the provider’s serving cost, and the top 1 percent for 22 percent. Then test the plan’s sensitivity to that concentration. If the heaviest band’s use triples to 15,000 units, which agents running in the background make plausible, the expected cost rises to $32.30 and the plan loses $23,000 a month for every 10,000 subscribers. One subscriber in a hundred has turned the plan from profit to loss. A loss concentrated this narrowly makes metered pricing available if the provider can measure each subscriber’s use, and differentiated access if it can tell the heavy bands apart from the light ones. A limit set above the moderate band’s use would bound the loss without touching most subscribers, and it requires the same measurement. Priority and allocation become available only if the heavy bands also strain the provider’s capacity at busy times. The model’s figures say nothing about capacity, so that condition has to be established separately.

Step 5. Map one dated episode onto the analysis. Name the instruments the episode contains, and the condition each one relied on. The opening case is a complete example. A plan whose heaviest users strained capacity had sales paused (allocation, condition iv). A higher-priced plan was added for those users (differentiated access, condition iii). The middle plan’s allowance was cut and then restored (a limit, conditions i and ii, withdrawn under pressure from customers). The allowance was then recounted in tokens (metered pricing, condition iii). Record what the episode does not show as well: the provider’s distribution of use and its cost per unit are not public, so the mapping identifies the instruments without confirming the provider’s numbers.

Two disciplines make the model useful rather than decorative. First, keep the inputs explicit, so that a reader can see which assumption drives the result. In this example, the conclusion turns on the size of the heaviest band, not on the price. Second, keep step 4 tied to the conditions. The model shows which instruments the economics supports. It does not show which one a provider will choose, and a step 4 that names a single inevitable response has claimed more than the theorem allows.

### Chapter summary

A provider of AI incurs a cost every time a customer uses its service. Under a flat subscription, the provider’s revenue is fixed when the customer signs, while its cost is set by what the customer does afterward. Its capacity is finite and is bought long in advance. Together these conditions create provider cost exposure and the pressure to manage it.

Usage is concentrated. A small share of users accounts for most of the consumption, and the heaviest users in the reported data run several agents at once. A flat price set against average use can therefore be profitable on the average subscriber and still lose money on the plan, because the heaviest subscribers decide the provider’s exposure.

Break-even consumption and the unprofitable subscriber fraction turn the distribution into numbers. A change in the use of a small minority can turn a profitable plan unprofitable without any change in the average subscriber’s behavior.

THM-007 states the conditions under which metered pricing, differentiated access, limits, priority systems and allocation have an economic basis. Each instrument rests on particular conditions: measurement, the ability to tell customers apart, ongoing cost and the pressure to recover it, or finite capacity. The theorem explains why the instruments appear. It does not predict which one a provider will use, rank them, or claim that customers accept them.

Every instrument can be found in the market, and one provider used four of them within one quarter. Outcome pricing goes beyond the theorem’s list: the provider absorbs the cost of use and, in exchange, defines the unit it bills.

The provider’s position gives the buyer three openings, which later chapters develop. The provider’s meter can be duplicated, the instruments can be contracted for, and the party that defines an outcome holds the leverage when outcomes are billed.

### Key terms

**Provider cost exposure.** The extent to which a provider bears costs that vary with its customers’ use, and with the capacity that use requires, rather than with the revenue those customers have committed.

**Break-even consumption.** The amount of use at which the cost of serving a subscriber equals the subscription price: the price divided by the cost of serving one unit of use. A subscriber who uses more is served at a loss.

**Unprofitable subscriber fraction.** The share of a provider’s subscribers whose use exceeds break-even consumption. It shows how much of the subscriber base the provider serves at a loss, though not how large that loss is.

**Metered pricing.** Pricing that records measured units of use and converts them into charges, or into an allowance the charge covers, according to stated rates or rules. It moves the variation in cost from the provider to the buyer.

**Outcome pricing.** Pricing in which the provider charges for a defined result rather than for use or access, and absorbs the cost of the use the result required. The provider takes on the variable cost and, in exchange, defines the unit that is billed.

**Stylized provider model.** The five-step calculation that tests a flat price against a distribution of use: break-even consumption, the unprofitable subscriber fraction, expected profit, the instruments the shape of the loss makes available, and the mapping of one dated episode onto the result.

### Discussion questions and problems

## [DISCUSSION QUESTIONS]

**1.** In the opening case, the economics supported reducing the two-hundred-dollar plan’s allowance, and the provider withdrew the reduction anyway. Using what THM-007 does and does not claim, explain why a provider might decline an instrument the theorem supports. What would have to be true for the reduction to return?

**2.** Two providers sell the same subscription at the same price, and their average subscribers use the same amount. One provider’s use is spread evenly. The other’s is concentrated in its top 5 percent. Which provider is more exposed, and what single piece of data would you ask each provider for before signing a multi-year contract?

**3.** Under outcome pricing, the provider defines the billable unit. List the questions a buyer should have answered in writing before accepting a provider’s definition of a resolved inquiry. Which of them would you refuse to leave to the provider?

**4.** Chapter 1 argued that a flat price relocates the meter to the provider rather than abolishing it. Trace where the meter sat at each stage of the opening case. At which stage did the buyer first see the unit the provider had been counting all along?

**5.** From December 2026, the opening case’s subscribers drew on one allowance counted in tokens across two products. Using Chapter 2’s record flow, explain what a company buying these subscriptions for its staff would need to record in order to know which teams were consuming the allowance, and why the provider’s usage page would not be enough.

## [PROBLEMS]

**P1 · Worked.** A thin margin and a heavy tail

A provider sells a subscription at $20 a month. Each unit of use costs it four cents to serve, and its capacity comfortably exceeds demand at all hours. Its subscribers fall into five bands: 60 percent use 150 units a month, 25 percent use 400, 10 percent use 900, 4 percent use 2,500 and 1 percent use 10,000. Run the stylized provider model.

Step 1. Break-even consumption is $20 divided by four cents, or 500 units a month.

Step 2. The bands using 900, 2,500 and 10,000 units exceed break-even, so the unprofitable subscriber fraction is 15 percent.

Step 3. The costs of serving one subscriber in each band are $6, $16, $36, $100 and $400. The weighted average is 0.60 × $6 + 0.25 × $16 + 0.10 × $36 + 0.04 × $100 + 0.01 × $400 = $19.20. Expected profit is 80 cents a subscriber, or $8,000 a month for every 10,000 subscribers. The two profitable bands earn $94,000, and the three unprofitable bands lose $86,000.

Step 4. The plan is barely profitable, and its losses are concentrated. The top 5 percent of subscribers lose $70,000 of the $86,000, and they account for about 42 percent of the provider’s serving cost. A small increase in their use would turn the plan unprofitable. Because the provider can presumably measure each subscriber’s use, metered pricing is available, for example an allowance with charges beyond it. Differentiated access is available if the heavy bands can be offered a separate plan. A limit set well above 900 units would bound the loss while leaving 95 percent of subscribers untouched. Priority and allocation have no basis in this case, because the problem states that capacity exceeds demand at all hours, so condition (iv) does not hold.

Step 5. The opening case is the closest dated match: a provider added a higher-priced plan and recounted its allowance in tokens, using differentiated access and metered pricing. The case also contains allocation, which this provider’s figures do not support. The mismatch is informative. It indicates that the opening case’s provider faced a capacity constraint that this provider does not.

**P2 · Guided.** A plan that fills the building at peak hours

A provider sells a subscription at $100 a month. Each unit of use costs it twenty cents to serve. Seventy percent of subscribers use 200 units a month, 20 percent use 450, 8 percent use 1,500 and 2 percent use 6,000. At peak hours, the provider’s capacity is fully used, and requests from every band wait in the same queue.

Steps 1 to 3 are completed for you. Break-even consumption is 500 units. The unprofitable subscriber fraction is 10 percent. The expected cost of serving a subscriber is $94, so expected profit is $6 a subscriber, or $60,000 a month for every 10,000 subscribers.

Complete steps 4 and 5. For step 4, identify every instrument the shape of the loss and the capacity constraint make available, and name the condition from THM-007 that each instrument requires. Explain why this provider has a basis for a priority system that the provider in P1 does not. For step 5, choose one dated episode from this chapter, map it onto your analysis, and state one thing the episode does not show.

**P3 · Independent.** Reading a provider’s plan menu

In December 2026, Anthropic’s pricing page listed a Max plan at $100 a month with five times the usage of its Pro plan every five hours and every week, priority access at high traffic times, and $100 a month in API credits. It listed an Ultra plan at $200 a month with ten times the Pro plan’s weekly usage and no five-hour limit for verified accounts. Classify each feature of the two plans as one of the five instruments THM-007 names, and state the condition each one relies on. Then identify which feature is a response to finite capacity rather than to cost alone. Finally, list two facts about the provider’s position that the plan menu does not reveal, and explain why a buyer negotiating a contract would want them.

*Interleaving: question 4 requires Chapter 1’s meter relocation, and question 5 requires Chapter 2’s record flow.*

<<<<< END DOCUMENT 1 >>>>>

<<<<< BEGIN DOCUMENT 2: REFERENCE EXTRACT >>>>>

# Chapter 4 review: reference extract

Everything the reviewer grades against, extracted verbatim from the book's planning documents.

## 1. Part II and Chapter 4, from the structure document

### Part II: The Science
Purpose: what is true, before what to do. Fully worked examples throughout.

4. The Playing Field
   - Big idea: providers carry variable cost against often-fixed revenue; the resolution mechanisms (meters, tiers, limits, priority) are economically derivable.
   - Competency: C5. Anchor theorem: THM-007.
   - Craft section: the stylized provider model (flat-rate profitability under skewed usage).

## 2. Competency C5 and assessment 5, from the exit competencies

Competency C5: Model the provider side: why fixed revenue against variable cost is unstable, and which mechanisms (meters, tiers, limits, priority, allocation) its conditions make available.

Assessment 5: Stylized provider model: compute unprofitable subscribers under flat rate given a skewed usage distribution; identify the mechanisms the loss makes available, each tied to its THM-007 condition, with no ranking; map one documented episode (cited, dated) onto the mechanism menu.

## 3. The approved chapter plan, with the author's rulings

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

## Rulings at sitting 1, 2026-12-08 (all A; Decision 92)

1. Opening case: OpenAI's Pro 200 plan, September to December 2026.
2. No adoption order. Each mechanism is tied to the THM-007 condition that
   makes it available; craft step 4 reworded to match.
3. Outcome pricing: one dated box after the five mechanisms, marked as beyond
   THM-007's list.
4. LEM-013 moves to Chapter 5 or 7, chosen at that chapter's plan.

## 4. The author's style governance, which leads the prose standard

### Governing House Style

**Concrete Management Prose v2** is the governing style guide for the AI Operations Management textbook.

Use it for all primary explanatory prose, including chapters, definitions, frameworks, transitions, managerial analysis, and conclusions. The book should explain AI through visible organizations, actors, decisions, workflows, costs, risks, and outcomes. Paragraphs should generally begin with their main business claim and move in a smooth line from claim to mechanism, concrete case, and consequence.

The prose must be clear on the first read, calm in rhythm, concrete in language, and disciplined about evidence. It should avoid abstraction for its own sake, choppy LinkedIn-style cadence, rhetorical inflation, ornamental punctuation, and em dashes.

### Narrative Overlay: *The Big Short*

The *Big Short* style system is a limited narrative overlay, not a competing house style. Use it selectively in chapter openings, case studies, and moments where a real person's encounter with a system makes the system easier to understand.

The overlay may contribute:

- Concrete details, dates, numbers, and proper nouns
- Plain-English translations of technical terms
- Definitional reversals and euphemism-unmasking when the evidence supports them
- Dry understatement and occasional earned humor
- A short concluding sentence that lands an already-established point

Do not import the following features into the textbook's ordinary explanatory prose:

- Character-first structure as the default way to explain an idea
- Paragraphs that delay the thesis until the end
- Frequent fragments, one-line paragraphs, or punchline-driven cadence
- A contemptuous or prosecutorial narrator
- Dense dialogue or quotation as a substitute for explanation
- The ban on headings, lists, tables, and other teaching devices
- Frequent em dashes or parenthetical asides

### Precedence Rule

When the two systems point in different directions, **Concrete Management Prose v2 governs**. The *Big Short* overlay may add texture and narrative energy only when it preserves the textbook's clarity, smoothness, precision, and managerial purpose.

### Practical Test

Before retaining a narrative flourish, ask:

1. Does it make the mechanism easier to see?
2. Does it preserve the paragraph's clear business claim and logical movement?
3. Is the force earned by the facts and explanation?
4. Would removing it make the passage less concrete or less memorable, rather than simply less stylish?

If the answer is no, revise toward Concrete Management Prose v2.

## 5. The seven craft criteria, from the prose standard

## 26. The craft criteria, and how Stage 4 grades this standard

Stage 4 has two halves. The mechanical half is `voicecheck.py`. The judgment half
reads the chapter against the criteria below and records a finding per criterion.
They appear as sub-checkboxes in every generated checklist, and `status_check.py`
fails a Stage 4 marked passed with one left open and unexplained.

**There are SEVEN, and C7 is new.** C1 through C6 carry their numbers from the
retired craft file so that Chapter 1's record stays readable, with C3 and C6
restated to match this standard. C7 grades the core principle, which nothing graded
before and which is the failure the rejected draft committed most often.

- **C1. Concrete particular.** Every abstraction carrying argumentative weight is
  anchored to a named, specific instance. Bounded by the fifty-year rule, so it
  lives mostly in cases, worked examples and craft artifacts.
- **C2. Context and stakes.** Every mechanism states the conditions that made it
  available and what it settles, not only what it does. No mechanical proxy exists.
- **C3. Claim first.** The main point of a paragraph is visible in its first
  sentence or two. Findings lead, qualifications subordinate, no throat clearing.
  Restated from "front-loaded sentences" to match section 5.
- **C4. Deliberate rhythm.** Sentence length varies, mostly 12 to 24 words, with a
  short sentence after a long explanation. No long stretch at a uniform length.
- **C5. Paragraph close.** Paragraphs end on the load-bearing clause, not a
  trailing qualifier and not a cross-reference.
- **C6. The guard holds, in both directions.** No hero or villain framing, no
  populist register, no character-driven causation where a structural account is
  available. **And no false sophistication:** no abstraction where an ordinary word
  is available, no aphorism standing in for an explanation. Restated, because the
  old guard watched only one direction and the book failed in the other.
- **C7. Business reality first.** No paragraph opens on a framework, category or
  conceptual distinction where a business statement is available. Every coined term
  arrives after the mechanism it names.

**Read adversarially and by section.** For each criterion, quote the WEAKEST passage
in the chapter and rule it, rather than asking whether the criterion is met. Read
the per-section table, never the chapter average alone.

---

## 6. Openings, cases and dated boxes, from the prose standard

## 33. Openings, cases and dated boxes: the overlay in operation

Added 2026-12-08 under Decision 94. Dan's governance text above says where the
overlay may be used and what it may bring. This section says how, because the
rules in sections 3 to 11 were written for the teaching body and nothing in this
file addressed a case. The gap showed on Chapter 4's first draft: its opening case
ran five paragraphs of dates and quotations before the reader learned why any of
them mattered, and it passed every rule here.

**1. A fact in a case carries its meaning with it.** Every cluster of facts (a
date, a figure, a quotation) is followed, within a sentence or two, by a sentence
that says what the fact shows. The facts stay. What they need is the connective
tissue section 18 already requires of the teaching body. A chronology that stores
its interpretation for the final paragraph is the thesis-delay the governance text
bans, applied to a whole case.

**2. The case states its stakes early.** By the end of its second paragraph an
opening case has told the reader what is at stake and why this episode belongs in
this chapter. It does not announce the chapter's argument (section 18's ban on
signposting stands). It shows the business consequence the chapter will explain.

**3. The overlay's tools, inside the guard.** Concrete detail, plain-English
translation, dry understatement and a short landing sentence are welcome in
openings, cases and dated boxes. Each is held to the practical test above and to
C6: understatement never becomes contempt, and euphemism-unmasking names what a
term hides only where the cited evidence shows it. Actors stay neutral (section
20). The force comes from the facts, never from the narrator's attitude.

**4. Dated boxes follow the same rule at small scale.** A dated box opens with the
sentence that says why the evidence is there, then gives the evidence. A box that
is only a list of dated facts fails rule 1.

**5. How Stage 4 reads it.** The review reads the opening case and every dated box
against rules 1 to 4 and the practical test, and quotes the weakest passage, as it
does for C1 to C7. This is graded inside C2 (context and stakes) and C3 (claim
first), whose wording in the checklists is unchanged.

---

<<<<< END DOCUMENT 2 >>>>>

<<<<< BEGIN DOCUMENT 3: CHAPTER 1, THE EXEMPLAR >>>>>

Part I · The Argument

# The Category Error

## [OPENING CASE]

## Two subscriptions, one correction

*Dated: June 2025 to June 2026. Vendor actions, dates, and figures are sourced. The buying organization is a composite.*

Twenty dollars per developer, per month. In the spring of 2025, that was the price of Cursor, an AI coding assistant. A software team bought one Cursor license for each developer who would use it, the way it bought every other software tool. The expense went into the budget next to the ticketing system, the design software, and the password manager.

Cursor was useful, and it was cheap. Once the agreement was signed, nobody in finance had a reason to look at the line item again. Nothing about a twenty-dollar seat demanded attention. But beneath every seat, a meter was running.

On June 16, 2025, the twenty dollars stopped being a price and became a balance. Cursor replaced the Pro plan’s monthly allowance of five hundred requests to external models with a twenty-dollar credit for frontier-model usage. Each request now drew down that credit at the model provider’s API rate. The subscription still cost twenty dollars a month. What it bought had changed completely.

Light users barely noticed, because their activity stayed inside the included credit. Heavy users had no such cushion. For them, a handful of prompts could exhaust the credit, after which additional usage was priced at the underlying API rates. The change landed hardest on the customers who relied on the product most and often got the most value from it. Many faced charges they had not anticipated or budgeted for.

On July 4, less than three weeks after the change, Michael Truell apologized and promised refunds for charges incurred during the transition. Truell is chief executive of Anysphere, the company behind Cursor. His explanation reduced the whole dispute to arithmetic: the newest models consumed far more tokens on long-horizon tasks than a flat monthly price could cover.

GitHub moved almost at once. On June 18, 2025, two days after Cursor changed its plan, GitHub began enforcing monthly premium-request allowances for Copilot and letting customers pay for usage beyond them. Then it spent a year preparing something larger.

On June 1, 2026, GitHub stopped measuring standard usage in requests and started measuring it in credits. The credits reflected the tokens each customer consumed and the published rate of the model that customer selected. Customers got advance notice and could preview their charges before the bill arrived. Every plan included an allowance, and annual subscribers kept premium-request pricing until their subscriptions expired. The subscription price did not move by a dollar. What the dollar bought did.

Microsoft’s scale changed how the correction arrived. It did not change whether the economics required one. On January 28, 2026, four months before that change, the company told investors on its earnings call that Copilot had passed 4.7 million paid subscribers and was growing 75 percent year over year. If a provider can fund the gap between a flat price and the cost of what that price buys, it controls the timing and the form of the correction. That control is what buys advance notice, a published schedule, and tooling that shows customers the effect before it lands. If it cannot fund the gap, the gap sets the timing instead. Scale made the correction orderly. It did not make the variable cost disappear.

Seen from the buyer’s side, the two corrections looked nothing alike. Cursor changed its plan without warning, then apologized and issued refunds after customers objected. GitHub announced its change in advance, published a schedule, and gave customers tools to preview the effect on their bills. The execution differed. The economic correction was the same.

Both products had been sold and bought like conventional software: one seat, one flat price, a cost fixed when the contract was signed. Underneath, the provider carried a variable cost. Every request consumed computing resources, and heavier use pushed that cost up while the revenue from each seat stayed put. Once serving heavy users cost more than the subscription could support, the provider changed the terms, and it alone decided when and how. Customers did not have to approve the change, or even know how many tokens they were consuming, for it to reach them. The movement ran one way: away from unlimited use at a flat price, toward plans that tied allowances, credits, and additional charges to consumption.

The buyers had not picked the wrong vendors, and the tools had not failed. The buyers had made an **error of category**. They bought access to a metered resource and managed it as conventional licensed software, on the assumption that the subscription price fixed the cost. What had looked like fixed-price software turned out to be a consumption-based resource, all at once.

### 1.1 The purchase that is not one

> **DEFINITION CALLOUT · Access price**
>
> The stated amount an organization pays for the right to use an AI capability, usually per seat or subscription. It does not include additional costs based on how much AI the organization actually uses.

> **DEFINITION CALLOUT · Software access model**
>
> A purchasing model in which an organization pays a fixed price for access to software, usually per seat or subscription. Because additional use creates little or no additional cost, the organization manages who has access rather than how much of the software each user consumes.

The buyer read the transaction through the conventional software model. Under that model, an organization buys licenses that give a set number of employees access to a program. Once a seat is paid for, more use costs almost nothing more. An employee who opens the program a thousand times a day costs the same as one who opens it once a week.

So the organization fixes its cost when it signs the contract. Procurement negotiates the number of seats and the price of each one. That per-seat amount is the **access price**. After the purchase, the organization manages access, not consumption: who has a login, how many seats are active, when the contract renews.

**The software access model** is not flawed. It describes licensed software accurately, and organizations have refined it through decades of enterprise purchasing. The trouble starts when buyers carry it over to AI.

An AI assistant may be sold like a program licensed by the seat, but every task calls a model and consumes computing resources. How much it consumes depends on factors such as the model selected and the size of the request and response. Every additional use therefore creates an additional underlying cost, whether the provider bills it right away or absorbs it for a while. AI access may be packaged like licensed software. AI use behaves like a metered resource.

That leaves a mismatch between what the organization manages and what its AI systems consume. Access management asks who can use the tool and how many seats are active. Resource management asks how much AI the work consumes, what that consumption costs, and what value the work returns. An organization that manages only access to a metered resource is measuring the wrong quantity. It counts seats while tokens, requests, and credits determine usage and cost. It has the right tool and the wrong economic model.

### 1.2 The consumption event

> **DEFINITION CALLOUT · Consumption event**
>
> A single use of an AI system that consumes metered computing resources and creates an underlying cost greater than zero, whether or not the buyer is charged for it separately. A consumption event may be measured in tokens, requests, credits, compute time, or another equivalent unit. It is the basic unit of consumption tracked in AI Operations Management.

AI Operations Management starts from a single unit of measurement: **the consumption event**. Every time an employee, a workflow, or a product calls an AI model, the system consumes computing resources and creates one. The meter records them. The invoice adds up their cost.

Its anatomy is simple, and Figure 1.1 shows the parts. Something goes into the model: a prompt, a document, a conversation history. The model computes. Something comes back: a completion, a suggestion, an answer, a tool call.

While that happens, a meter records the resources consumed. Providers typically count them in input and output tokens, the units into which a model divides the material it reads and generates. The provider logs those units in a usage ledger, even when the buyer never sees the individual event.

That opens a gap in what each side can see. The provider sees a stream of metered consumption. The buyer may see one flat charge at the end of the month. Token counts can climb into the millions behind that fixed price, and the buyer often has no reason to look until usage breaks through an allowance or additional charges start to appear.

[FIGURE 1.1. Drawn figure, not reproduced here.]

**Figure 1.1.** Anatomy of a consumption event. The system assembles an input, the model performs the computation, and the system returns an output. A meter records the resources consumed by the event. In most cases, the provider retains this event-level record, while the buyer receives only an aggregate usage total or charge.

To manage cost, AI Operations Management has to measure it in the unit in which consumption is recorded. There are three candidates: the seat, the task, and the consumption event.

A seat measures access, not use. Two employees on identical seats can consume vastly different amounts of AI. A task is the right unit for business value, because it ties AI use to finished work. But a task cannot measure cost reliably, because one task may need a single model call and another may need hundreds.

The consumption event is the unit that works for cost. It is the smallest recorded use of AI that consumes computing resources and creates an underlying cost, and it is what the provider’s usage meter captures. Costs can be attributed to users, tasks, workloads, and workflows only by tying those categories back to the events that produced them. Later chapters roll events up into those larger operating units. Because every total starts from recorded events, the organization can trace it back to actual consumption and reconcile it with the provider’s invoice.

A seat measures access. A task measures value. A consumption event measures use and cost.

[FIGURE 1.2. Drawn figure, not reproduced here.]

**Figure 1.2.** Two purchase models. Under the seat model, the buyer pays a fixed price for access, so cost remains flat as usage rises. Under the event model, each consumption event adds to the total, so cost rises with usage.

The seat model and the event model are two different cost structures, not two descriptions of one cost. The seat model is the software access model defined in 1.1. The event model is the **resource consumption model**, in which every use is a metered consumption event. Figure 1.2 makes visible what a flat subscription price can hide.

A contract can package AI as fixed-price software without making the underlying cost fixed. If the buyer manages seats while consumption governs the economics, the mismatch stays invisible until the provider changes the terms or additional charges appear, on the provider’s schedule, not the buyer’s.

### 1.3 The flat-rate objection, answered

The objection writes itself, and it sounds like common sense: “We pay twenty dollars per seat each month. Our price is fixed, and the provider never bills us by the token. From our perspective, this is simply software.”

On the invoice, the objection is exactly right. A buyer who pays a flat monthly price is not secretly being billed by the token. The trouble is the leap from the invoice to the resource. A flat price does not switch the meter off. It moves the meter across the table, from the buyer’s side to the provider’s, where it keeps running. This is **meter relocation**.

Behind every flat price sits a bet. The provider still measures what each customer consumes, and it sets the price on an estimate: how much the average customer will use, and what that use will cost to serve. The bet pays as long as subscription revenue covers the total cost of serving the customer base.

It stops paying when customers stop behaving like the estimate. If a small group of heavy users consumes a disproportionate share of the resource, the money collected across all customers may no longer cover the provider’s cost. Something then has to give. It is the price, or the product’s limits, pulled back into line with consumption.

The provider has several ways to pull. It can raise the subscription price, charge for usage above an allowance, redefine the allowance in tokens or credits, or cap consumption outright. Chapter 4 examines these instruments in detail. The method varies; the direction holds. What the customer receives becomes more closely tied to what the customer consumes.

The buyer is absent from that decision. The provider holds the meter, carries the variable cost, and decides when the existing terms have stopped working. A flat price can hide the meter from the buyer. It cannot stop the provider from acting once the numbers turn against it.

None of this requires a careless vendor or a badly run one. It follows from the economics of deployed AI, and the AI Business Economics registry states it as a theorem.

> **THEOREM PANEL · Theorem 1 · THM-009**
>
> *AI Use Is Resource Consumption, Not Merely Software Access*
>
> Within a defined deployment and cost boundary, if:
>
>   (i) an AI activity requires compute, and executing it consumes resources;
>
>   (ii) production scaling expands the surface over which that activity is used;
>
>   (iii) the buyer’s total cost extends beyond the access price; and
>
>   (iv) measurement makes resource use, or the cost-bearing activity, visible;
>
> then that AI use is a resource-consuming operating activity, not merely software access.

In this book, a theorem is a statement established within a defined system from earlier propositions and lemmas. It is not a lesson drawn from Cursor and Copilot. Those episodes illustrate the result; they do not prove it. Theorem 1, like every theorem here, holds only where its stated conditions hold.

The claim is narrow by design. Theorem 1 does not say that flat-rate AI subscriptions are impossible, and it does not predict that every provider will reprice them. What it says is plainer. When an AI activity requires computation, each execution consumes resources. As employees, workflows, and products use that activity at greater scale, the consumption grows with them. Once the stated cost boundary includes the cost of those resources, the access price alone can no longer describe the economics of the activity.

The fourth condition asks for less than it seems to. It requires that the resource use be measured somewhere, not that the buyer can see it. The provider’s meter satisfies it, even when the invoice shows one flat charge. The business is operating a resource-consuming activity, not merely accessing software.

> **DEFINITION CALLOUT · Meter relocation**
>
> The placement of consumption metering on the provider’s side of a flat-rate subscription. The buyer pays a fixed price for access, while the provider continues to measure actual use. The provider sets the flat rate based on expected consumption and may change the price, allowance, or usage limits when actual consumption exceeds that expectation.

Consider the flat monthly subscription to ChatGPT. It does not contradict any of this. The price states what the buyer pays for access under a particular plan. It says nothing about how much computing capacity the buyer consumes, what that consumption costs, or whether the provider is absorbing the cost inside the subscription. Buyers may file the charge as one more SaaS expense, because that is how the invoice presents it. But an invoice records a commercial arrangement, not the operating economics beneath it. The subscription buys access. Every use still consumes a resource.

The public record already shows the pattern running its course, in more than one costume. Some providers moved straight to usage-based pricing. Others kept the flat subscription and added allowances, credits, or hard limits on consumption. The instrument changes from case to case. The correction is the same: what the buyer receives is brought back into line with what the buyer consumes.

> **DATED EVIDENCE BOX · Dated: January 2025**
>
> OpenAI provided an early example. Chief executive Sam Altman said publicly that the company was losing money on its two-hundred-dollar Pro subscriptions because subscribers used them more than the price had assumed. He also acknowledged that he had personally set the price. The problem was not the price of access. Actual consumption had exceeded the assumption built into it.

> **DATED EVIDENCE BOX · Dated: July 2025**
>
> Claude Code customers encountered the same economic correction through tighter limits rather than a higher subscription price. Subscribers reported that they were reaching their plans’ usage limits sooner, although Anthropic had given no notice of a change. Many had not realized that their subscriptions were subject to such limits at all. Anthropic acknowledged the reports but did not confirm that it had altered the plans. Those reports were published on July 17, 2025.
>
> Eleven days later, the company announced two new weekly usage caps in addition to its existing five-hour limits. The caps would take effect the following month for all Pro and Max subscribers. Max subscribers could continue using Claude Code beyond those limits by purchasing additional usage at standard API rates. The subscription price remained intact, but the amount of consumption included within it now had a clearer boundary.

> **DATED EVIDENCE BOX · Dated: February to May 2025**
>
> Duolingo, the language-learning company, sells a premium subscription tier, Duolingo Max, with features built on generative AI. In its fourth-quarter 2024 shareholder letter, the company reported that quarterly gross margin had fallen by about 120 basis points year over year to 71.9 percent. It attributed the decline to increased generative AI costs associated with growing Duolingo Max adoption and to lower advertising margins, partly offset by a greater subscription share of revenue. Its first-quarter 2025 letter said Duolingo Max came “with variable costs that we are actively managing.”

The Cursor and GitHub Copilot episodes that opened this chapter followed the same script. Within twelve months, two widely used AI coding products each revised their subscriptions so that what customers received more closely reflected what they consumed. In both cases the provider kept measuring usage beneath the flat price, decided for itself when the terms had stopped working, and changed them on its own schedule. The flat rate never removed the meter. It put the meter, and control over the correction, on the provider’s side of the transaction.

### 1.4 What follows if this is true

Once deployed AI is seen as a resource the organization consumes, the management job looks familiar. Businesses already know how to run resources that move through daily operations. Take a manufacturer that depends on steel. Counting how many employees may order steel measures access to the resource. It does not manage the resource. The company has to know how much steel its operations need, to what specification, at what cost, where it goes, and what value it helps create. The same logic applies to AI.

So before it buys, the company forecasts demand, sets a budget, and evaluates suppliers against its requirements. During production, it compares actual use with the plan and tracks how much steel each product line takes.

When supply is short, it allocates steel by business priority. And it charges the steel to the profitability of each finished product, so that a product consuming more steel than its margins can support shows up, and management can respond.

None of this is unique to manufacturing. It applies to any resource that costs money as it moves through an organization. Managing such a resource means being able to answer five questions:

What is the organization buying, and what requirement must it meet?

How much does it expect to consume, and how will it know when actual use departs from the plan?

Where is the resource being used?

Who decides how it is allocated when there is not enough?

What value does the organization receive in return?

An organization that cannot answer them is not managing the resource, whatever its organizational chart or policies say. It is receiving invoices and paying them.

Deployed AI is one of these resources. Every time an employee, workflow, or product uses AI, the organization consumes computing resources and incurs a cost. Total consumption rises with the volume of work, and as a deployment succeeds, that volume usually grows.

Yet most organizations do not manage AI usage through a single, coordinated discipline. Responsibility is split across existing functions. Procurement negotiates the contract. Cloud cost management monitors infrastructure spending. Engineering tracks the systems it operates. Finance allocates the costs it can trace. Each function manages one piece of the resource. None manages it from purchase through consumption to business return.

These functions were built before deployed AI created a resource that crosses all of their boundaries. AI usage therefore touches several owners and belongs fully to none. Chapter 14 distinguishes the subject of this book from these neighboring disciplines. What is missing is not attention. It is a management system that pulls the separate responsibilities together.

Organizations that would never let material move through a plant without a record often let AI consumption run through daily work unrecorded. The five questions go unanswered, and the reason shows up in three places.

First, the organization tracks the wrong quantities. A company used to seat-based software tracks headcount, license utilization, and renewal dates. None of them shows how much AI the organization consumes or what produces the bill.

Second, the organization has no record of use. Under a seat-based contract, each additional use costs nothing at the margin, so the buyer has little reason to record it. Under an event-based model, every use consumes resources and can add to the bill, yet a company that has not built a meter cannot show which work produced that consumption. The invoice will not tell it. The invoice reports the total, not the uses behind it.

Third, the organization has no basis for accountability. Finance cannot assign a cost to the team, workflow, or product that incurred it unless the company can trace the cost back to the work. A cost assigned to no one is defended by no one.

None of this is negligence. The organization inherited these gaps from the seat-based software model, just as it inherited the missing owner. It never decided to stop metering software use. It never started, because the software it had bought for three decades never required it. Enterprise procurement built a management system around the economics of the license (count the seats, track utilization, manage renewals), and that system worked.

AI often arrived in the same packaging, through the same vendors and procurement channels, at first at a price low enough to approve without much debate. So the organization managed it as one more license. The system did exactly what it was built to do. It kept reporting seats, utilization, and renewal dates even after those numbers had stopped explaining consumption and cost.

Scale is what breaks the arrangement. While AI is a pilot, the organization can afford to manage it as a software license: one team, a few seats, a bill too small to matter against the larger software budget. Production changes that. AI usage then grows with the volume of work the system performs. A contact center does not merely add licensed users. It applies AI across the conversations and workflows those users handle, and every time the system does work, it generates a new consumption event.

The contact-center deployment worked through later in this chapter shows the gap. It runs on roughly five thousand seats and generates tens of millions of consumption events a month; the craft section does the arithmetic. At pilot scale, seat count is a harmless simplification. At production scale, it is a blindfold.

> **DATED EVIDENCE BOX · Dated: June to September 2026**
>
> In June 2026, Meta told about 6,000 employees in a memo that internal AI use had grown exponentially and that the company was “tracking to spend billions on internal use alone in 2026.” In September 2026, the Financial Times reported that Tinder’s chief technology officer, Vinay Kuruvila, said the company’s AI spending had risen from an annual rate of $1 million in January to $10 million by July.

That problem defines the work of the rest of the book. Once AI consumption moves through daily operations and produces variable cost, the organization needs a system for measuring, assigning, and governing it. No existing management practice offers that system assembled. The remaining chapters build it.

### 1.5 What this book is not

This book picks up after an organization decides to deploy AI. It does not explain how models work inside, so it carries no account of architectures, training, or weights. It does not teach prompt engineering or offer techniques for improving a model’s output. It does not help leaders find problems that AI might solve. Each of these subjects has its own purpose and literature, and Chapter 3 explains where each ends and AI Operations Management begins.

Its subject is the deployed resource itself: what AI consumes as employees, workflows, and products use it; what that consumption costs; and how the organization measures, assigns, and governs both. The decision to deploy creates the need. This book is about managing what comes after.

## [CRAFT SECTION]

## The consumption-event inventory

*The contact-center setting and approximate agent population are drawn from the cited study. The event architecture and all volume assumptions are stipulated for this exercise.*

A seat count shows how many people can use an AI system. It says nothing about how much AI activity their work generates. **The consumption-event inventory** swaps that administrative count for an operating view of the deployment: each kind of consumption event, the resources it consumes, where that consumption is measured, and what the seat count leaves hidden.

It is the first artifact the reader produces in this book, and later artifacts build on it to trace consumption, assign costs, and compare those costs with the value created. So it has to be specific enough to run against an actual deployment.

The procedure has four steps.

**Step 1: Enumerate the event types.** List every distinct kind of consumption event generated by the deployment. Begin with the work the system performs, not with the number of employees who have access. A single deployment may classify a request, retrieve information, generate several responses, call a tool, and summarize the completed interaction. Each is a separate event type when it triggers its own measurable use of resources.

**Step 2: Identify the resource drivers.** For each event type, state what causes its resource consumption to rise. Common drivers include input tokens, output tokens, model calls, retrieval operations, tool invocations, and the amount of context processed. Do not assume that two events consume the same resources merely because they occur inside the same workflow.

**Step 3: Locate the meter.** State which system records the consumption and which party controls that record. The meter may sit with the model provider, the application vendor, the organization’s cloud environment, or an internal platform. A flat-rate contract does not remove this step. It means only that the provider may hold the operational meter while the customer sees a fixed price.

**Step 4: State what the seat count conceals.** Estimate the volume of each event type over a defined period. Show the operating assumptions behind the calculation, then set the resulting activity against the number of seats. The aim is to expose the work, consumption, and cost drivers that the seat count alone cannot show, rather than to produce a bigger number.

Take a customer-support organization that has deployed a generative AI assistant across its contact center. For each incoming customer message, the assistant drafts a suggested reply, drawing on a knowledge base and on the conversation so far, and the agent may edit and send it. The deployment covers a large agent population, on the order of five thousand agents, and the organization currently accounts for it as a per-seat tool.

Model inventory

**Step 1. Event types.** The deployment generates at least three: (a) a suggested-reply generation, triggered each time an agent asks the assistant to draft a response to a customer message; (b) a knowledge retrieval, triggered when the assistant pulls reference material to ground a suggestion; and (c) a conversation-close operation, in which the deployment summarizes or tags the resolved conversation.

**Step 2. Resource drivers.** For suggested-reply generation, the drivers are input tokens (the system instructions, the retrieved knowledge, and the conversation history assembled into the prompt) and output tokens (the drafted reply). The volume driver is the number of customer messages that receive a drafted reply, which scales with contacts multiplied by the number of turns per contact. For knowledge retrieval, the drivers are the number of retrieval calls and the tokens those calls embed and return. For the conversation-close operation, the drivers are input tokens (the full conversation) and output tokens (the summary or tags); their volume scales with the number of resolved conversations.

**Step 3. The meter.** The generation and close operations are metered on the provider’s side, by token. Retrieval is metered wherever the retrieval service runs. In the architecture stipulated here, the retrieval service is the provider’s managed index, metered by call and by token; an organization that operates its own vector store meters that step itself. Meter location is a property of the architecture rather than of the event type, which is why Step 3 directs the reader to locate the meter instead of assuming it. Under its per-seat plan, the organization receives a monthly invoice that shows only a seat count.

**Step 4. What the seat count conceals.** The seat count treats the agent population as a set of equal units: five thousand seats at one price. Put the volume drivers from Step 2 against it and the two quantities separate immediately. Stipulate, for this exercise, five thousand agents, each handling forty contacts on a working day, with six drafted replies per contact, one retrieval per drafted reply, and twenty-one working days in the month. Suggested-reply generations then run at 5,000 × 40 × 6 × 21, or 25.2 million events a month. Retrievals match them one for one at 25.2 million. Conversation-close operations run once per contact, at 4.2 million. The deployment generates roughly 54.6 million consumption events a month, which is about 10,900 events behind every seat.

Change any stipulated figure and the total moves; change none of them and the seat count still does not move, because the seat count is not a function of any of these quantities. Two agents on identical seats can consume amounts of the resource that differ by an order of magnitude: a high-volume agent handling long, reference-heavy conversations generates many times the consumption of a low-volume agent, at the same seat cost. The quantity that drives the bill is tokens per resolved contact. It does not appear on the seat line, and until the inventory names it, the organization is managing a number that does not govern its cost.

The inventory has done its job when the organization can see, for the first time, the shape of what it is buying. Not five thousand seats. A flow of tens of millions of consumption events, whose volume and intensity, not headcount, determine the bill.

### Chapter summary

The category error is now clear. Under the software access model, the organization fixes its cost at signing and manages the number of seats. Under the resource consumption model, every metered event adds to total cost, and the organization has to manage the resulting flow of consumption. These are different operating models, even when the provider packages both as software subscriptions.

The consumption event is the atomic unit of the second model: the smallest use of AI that consumes resources and creates an underlying cost, and the smallest unit whose consumption the provider’s meter records. Seats measure access. Consumption events measure use and cost.

A flat price does not erase the distinction. It relocates the meter to the provider, which keeps measuring consumption and decides when the commercial terms must change. None of this rests on a prediction about any particular vendor. It follows from Theorem 1: deployed AI is a resource-consuming operating activity, not merely software access.

The reader can now apply the consumption-event inventory to a deployment description: the event types it produces, the resources each consumes, where that consumption is metered, and which cost drivers the seat count conceals. The inventory makes the flow visible. It does not yet say how to manage that flow. Seeing it whole comes first.

### Key terms

**Category error.** The error of managing a metered resource as if it were licensed software. It rests on a false assumption: that the access price fixes the total cost. The tool is the right one and the vendor is not at fault. The economic model applied to the tool is wrong.

**Consumption event.** A single use of an AI system that consumes metered computing resources and creates an underlying cost greater than zero, whether or not the buyer is charged for it separately. A consumption event may be measured in tokens, requests, credits, compute time, or another equivalent unit. It is the basic unit of consumption tracked in AI Operations Management.

**Resource consumption model.** The economic model in which deployed AI is consumed as a metered resource. Each use creates a consumption event, and cost accrues with each event. It contrasts with the software access model.

**Software access model.** A purchasing model in which an organization pays a fixed price for access to software, usually per seat or subscription. Because additional use creates little or no additional cost, the organization manages who has access rather than how much of the software each user consumes.

**Access price.** The stated amount an organization pays for the right to use an AI capability, usually per seat or subscription. It does not include additional costs based on how much AI the organization actually uses.

**Metered resource.** A resource whose consumption is measured per unit of use, here in tokens or their equivalents.

**Flat-rate objection.** The claim that a flat per-seat price makes AI equivalent to licensed software; answered by meter relocation.

**Meter relocation.** The placement of consumption metering on the provider’s side of a flat-rate subscription. The buyer pays a fixed price for access, while the provider continues to measure actual use. The provider sets the flat rate based on expected consumption and may change the price, allowance, or usage limits when actual consumption exceeds that expectation.

### Discussion questions and problems

## [DISCUSSION QUESTIONS]

**1.** A colleague argues that your organization pays a flat per-seat price and never receives a token bill, so AI is a seat-priced good and the consumption model does not apply. Explain why the contract does not change the underlying economic model. Your answer should not depend on predicting how any specific vendor will price its product in the future.

**2.** The Cursor and GitHub Copilot episodes can be read as two companies changing their prices. Taken together, what do they reveal about where consumption was being measured all along? Why does the evidence become stronger when the two cases are considered together?

**3.** Section 1.2 treats the consumption event, rather than the user or the task, as the discipline’s atomic unit. Make the strongest case for using the task instead. What could a task-based discipline explain or manage more effectively? What would it lose by moving away from the event?

**4.** Construct the strongest flat-rate objection a capable skeptic could make after reading this chapter. Then answer it. Your response should explain why flat-rate pricing does not eliminate the underlying consumption problem without assuming that any particular subscription will eventually be repriced.

## [PROBLEMS]

**P1 · Worked.** Five hundred seats, one meter

A company purchases an AI coding assistant for five hundred employees at a fixed annual price per seat. The contract contains no token charges, and the finance team records the entire purchase as software expense. Over the next year, some employees use the assistant occasionally while others use it throughout the workday.

Using the resource consumption model, explain why the absence of a usage-based charge on the company’s invoice does not make seat count the underlying unit of AI consumption. Identify where the meter is likely to reside, what it measures, and what the per-seat price conceals.

Model answer

The company pays for the AI coding assistant by the seat, but the seat is the commercial pricing unit, not the underlying unit of consumption. The five hundred employees do not consume the same amount of AI simply because the company purchases five hundred licenses. An employee who uses the assistant several times a month generates far less activity than one who relies on it throughout the workday.

The underlying meter therefore sits behind the seat price. Each time an employee uses the assistant, the system processes a request and consumes computing resources. The provider can measure those consumption events even when it does not expose them as separate charges on the customer’s invoice. The flat annual price is built around assumptions about how much consumption the average seat will generate.

Seat count therefore conceals the actual cost driver. Two companies may each purchase five hundred seats while generating very different levels of AI consumption. The same difference can exist inside one company: a small group of heavy users may account for a disproportionate share of total consumption even though every employee carries the same accounting cost per seat.

Under the resource consumption model, the meter has not disappeared. It has moved to the provider’s side of the transaction. The company sees a fixed software price, while the provider sees the flow of consumption events that the price must cover.

Annotated reasoning

The response begins by separating the commercial pricing unit from the underlying consumption unit. The company buys five hundred seats, but equal seat count does not imply equal AI use. It then makes the hidden mechanism visible: each request consumes computing resources, and the provider can measure those events even when the customer never sees a usage-based charge. From there, the response explains what the seat price conceals. Users, teams, and companies with the same number of seats can generate very different levels of consumption. The conclusion follows directly: flat pricing changes where the meter is visible, not whether consumption exists.

**P2 · Worked.** Inventory a coding-assistant deployment

A software company has deployed an AI coding assistant to three hundred developers. The assistant provides inline code completions, answers questions in the editor, and can perform multi-step agentic tasks. Produce the consumption-event inventory for the deployment.

Model inventory

**Event types:**

(a) Inline completion: triggered as a developer types and the assistant generates a code suggestion.

(b) Editor chat query: triggered when a developer asks the assistant a question.

(c) Agentic task run: triggered when a developer delegates a multi-step task to the assistant.

**Resource drivers:**

Inline completions consume input tokens from the surrounding code context and output tokens from the generated suggestion. Each event may be small, but the total volume can be high because completions occur repeatedly throughout the workday.

Editor chat queries consume input tokens from the developer’s question and any code or file context supplied with it. They also consume output tokens from the assistant’s response.

Agentic task runs consume resources across multiple model calls rather than a single request. They may also invoke tools, inspect files, generate code, and repeat steps before the task is complete. For that reason, one agentic run can consume substantially more resources than a single completion or chat query.

**Meter:** The meter sits primarily on the provider’s side. The provider can measure token consumption and, for agentic tasks, additional activity such as tool calls or repeated model requests. Under a seat-priced plan, the buyer may see only the number of seats and the resulting subscription charge.

**What the seat count conceals:** Seat count does not show how much AI the developers actually consume. Two developers with identical seats may generate very different levels of usage. A developer who runs long agentic tasks throughout the day may consume far more resources than several developers who use only occasional inline completions.

The important cost drivers are therefore the number, type, and intensity of consumption events. In this deployment, agentic task volume and length are likely to be especially important. The seat count reveals none of that variation.

**P3 · Completion.** Inventory a document-review deployment

A legal operations team has deployed an AI assistant that extracts key clauses from each contract submitted, compares them against a policy playbook, and drafts a redline memo. Complete the inventory below by filling the blank column.

*Interleaving: none. This is the first chapter; problem sets begin reaching back to earlier chapters in Chapter 2.*

<<<<< END DOCUMENT 3 >>>>>
