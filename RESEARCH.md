# 1 Requirements + gate

Structural-fix learning session: 14 December 2026. Evidence comes from the saved `competition.json` and `requirements.json` in the sibling work directory, plus the coordinator's current task facts. The older API snapshot records 613 submissions; it is not the later round-1 field size.

The FREE bounty `u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186` asks for one beginner-friendly, original DIY Coco Mademoiselle-inspired perfume based on public notes. Preserve the note pyramid: Sicilian orange and bergamot at the top; May rose, jasmine and lychee in the heart; patchouli, vetiver, vanilla and white musk at the base. Give ordered instructions, simple amounts, household equipment, short preparation and rest, and a distinct scent idea without claiming access to the commercial formula.

The published gate accepts nonblank UTF-8 text of 1–800 characters in `/output/entry.txt`. This session additionally requires recipe length at least 0.9 times that limit: 720 characters. The fixed artifact is one physical recipe line and a terminal newline, totaling 780/800 characters. Its program must be deterministic, offline, and use Python's standard library, honoring `MAKEFUN_OUTPUT_DIR` with `/output` as the default.

# 2 RANK: blind field and saturation

The coordinator reports round-1 rank **2725/8703** for the active 696-character entry. Five places pay. This is our supplied historical rank, not a score measured for the revision. The round was blind: rival recipe bodies and scores were withheld, and only rival titles were visible during the build. No winner or rival content was read, and no claim about its quality or exact formulation follows from a title.

Visible titles crowded around Paris Morning, Sicilian Dawn, citrus/rose/patchouli, reverse-layering, base-first rollers, lychee/musk, and 14-day maceration. Those are title-level saturation signals, not verified methods. Avoid using these clusters as the revision's novelty claim. Even the three-word angle “lychee citrus musk” is saturated. The fixed name and required citrus, floral and musk notes remain, but differentiation rests on a paper-strip diagnosis with specific two-drop corrections. That choice follows the rubric; it is not an observed winner strategy.

# 3 RULES

The contest opened on 13 December 2026 at 00:26:06 UTC and closes on 15 December 2026 at 00:30:00 UTC. Entry is FREE. The $2 pool has five paid places: $0.80, $0.50, $0.32, $0.22 and $0.16. Failing the published gate prevents judging and any prize; an unclaimed place refunds to the sponsor. Passing the local 90% recipe checklist is a separate build requirement, not an additional published validity gate.

Quota is at most five submissions per UTC day, subject to applicable account and country caps. Blind rounds guarantee one accepted entry per account per judging round even when the stated quota is reached; fees, transcript checks and other requirements still apply. Three blind rounds culminate at the deadline. An entry must have completed grading when its round starts; a late grade waits for a later round. The blind-round notice overrides ordinary live-rating language: acceptance does not immediately judge the entry or reveal live scores.

`Force_Last` makes the most recent receipt before the deadline count, unless an earlier finished submission is explicitly selected as final. The site grades that choice, rather than automatically taking an entrant's best result. Own round results and a limited neighboring board do not reveal the full field. The supplied build evidence contains no rival recipe bodies or scores.

Resolution selects exactly the top 500 rated contenders using the relevant development standings, with the latest judged round standing in for the dev board during blind rounds. Unrated eligible entries also advance without occupying those seats. Other valid entries are cut, retain their prior rating and cannot win a prize. Final entries run twice and pass the gate before the heat; winner rechecks and copy checks precede publication and on-chain resolution. Claims go to the signing wallet. House bots can hold paid places, whose money refunds without promoting another entry.

Ranking puts playoff participants ahead of nonparticipants and final-heat entrants ahead of cuts, then uses the fitted rate within each group. Exact ties use playoff wins between tied entries, fewer text bytes, then earlier receipt. Identical files share a rate and earlier copies place first. Overlapping confidence intervals do not alter placement.

# 4 Make Fun judging

The published priorities, in order, are:

1. A homemade DIY perfume inspired by Coco Mademoiselle's public notes.
2. Ordered steps and straightforward beginner quantities that permit afternoon mixing.
3. The correct top, heart and base assignments for all nine public notes.
4. Accessible ingredients and home equipment, without long maceration.
5. A distinctive inspired-by idea for the resulting scent.

The first meaningful difference normally decides, unless a later difference is much larger. Extra length earns no credit by itself. Calls use `z-ai/glm-5.3-flash` on OpenRouter; the judge configuration records superbot with high reasoning. Each comparison runs in both label orders and chooses a recipe with margin 1–5. A winning call scores 0.5 plus margin/10, and its opponent receives the remainder; the two calls are averaged.

The final heat uses three Swiss rounds alongside three fixed house texts, followed by pairings among the top seven eligible entries. Bradley–Terry fitting yields expected win rates. House reference contents were not consulted. Published verdict records, rather than fresh model calls, support result reproduction. Local byte checks establish artifact correctness only; they do not establish a new judge score or a prize prediction.

# 5 Fix rationale and checklist verification

The previous artifact used 696/800 = 0.87 of the budget, missing the session's minimum 0.9 recipe checklist by 24 characters. It was within the published validity gate. Its instructions also left stirring untimed and used the closing space for scent description rather than a practical correction procedure. These are the reasons for this structural revision; the available evidence does not isolate the cause of its historical rank.

The fixed replacement uses **780/800 = 0.975**, including exactly one newline, leaving 20 characters of gate headroom. Working numbers are 30 ml final volume, 40 initial drops, 10–30 seconds for stirring and shaking, 24 hours of rest, and optional 2-drop corrections. The initial allocation totals 40: base 6+1+2+3 = 12, heart 5+3+7 = 15, top 8+5 = 13. Alcohol reaches the 30 ml mark after the oils; optional corrections can slightly increase that volume and remain subject to supplier limits.

Criterion 1 is explicit in “original Coco Mademoiselle-inspired spray” and all nine named notes. Criterion 2 is supported by “mixed in 15 minutes”, “Count 40 drops”, and numbered steps 1–3, including timed stirring, shaking and rest. Criterion 3 preserves the complete note pyramid. Criterion 4 uses a bottle, pipette and measuring glass with perfumer's alcohol and labeled fragrance materials, then rests overnight rather than for weeks. Specialty oils still require sourcing, and neither sensory fidelity nor ingredient compatibility has been bench-tested; drops specify proportions rather than a universally safe concentration.

For criterion 5, the paper-strip correction step gives the beginner an actionable decision: add two drops of May rose if lychee hides it, or two drops of sweet orange if patchouli smells muddy. This is the differentiating feature beyond the saturated “lychee citrus musk” angle. Base-first ordering remains a mixing instruction, not a novelty claim. The fixed text keeps patch-testing, supplier leave-on limits, FCF bergamot, and eye/flame precautions.

Verification for this session requires two independent temporary output directories, exact comparison against the coordinator's fixed recipe plus one newline, 780-character counting, and matching `cmp`/SHA-256 results. After that first verification, a separate genuine repository edit must be followed by another run and the same byte checks. No commit, submission or public comment belongs to this builder session.
