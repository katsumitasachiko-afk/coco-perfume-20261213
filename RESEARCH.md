# 1 Requirements

Source: supplied coordinator-verified make.fun API facts, 2026-12-13 ~00:0xZ. No other files or external sources consulted; research/selection only.

Bounty: "The Coco Mademoiselle Copycat Perfume Recipe Contest", slug `u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186`. Produce an original inspired-by homemade perfume from PUBLIC notes, without claiming the commercial formula: Sicilian orange + bergamot top; May rose + jasmine + lychee heart; patchouli + vetiver + vanilla + white musk base.

English; one recipe; ordered steps; explicit drops and one final volume; household tools; essential/fragrance oils and ordinary perfume solvent; afternoon mixing; rest <=48 hours. Include a distinct scent idea and brief practical safety. Final instruction requests one physical line: use that stricter format although the override permits multiple lines. Gate <=800 characters including line breaks; target 600-760. No word cap supplied.

# 2 RANK

613 submissions at fetch; blind rounds. No live ranks or scores are available. Rival recipe texts are withheld; only supplied titles and passed statuses are visible. Titles do not establish recipe quality or placement.

Visible title clusters: "Paris Morning", "Sicilian Dawn", "Sunday", "Mademoiselle at Home", and citrus/rose/patchouli variations. Specific titles advertise reverse layering, base-first rollers, lychee/musk fragrance oils, and a 14-day maceration. These suggest crowded concepts, not verified recipe contents. The 14-day title may conflict with the short-rest preference; its text is unavailable.

Inferred competitive pattern: executable quantities and ordered steps first, all nine named notes second, easy sourcing and short rest next, then a modest original balance. A lychee title or base-first method alone is unlikely to distinguish an entry. Selection therefore uses a juicy lychee-orange/rose accent and restrained vanilla, with a complete measured spray recipe. This is an inference from the rubric, not an observed winner pattern.

# 3 RULES

Gate: `/output/entry.txt`, UTF-8, 1-800 characters, not solely whitespace. Failure means never judged, below every judged entry, no prize; unclaimed valid-entry places refund to sponsor. Program/v1 harness: root `main.py` or `main.ts`, deterministic output, no network. Implementation is outside this turn.

Open; published 2026-12-13T00:26:06.000Z; closes 2026-12-15T00:30:00.000Z. FREE (`entryFeeUsd: null`). Stated pool $2; published places 1-5 pay $0.80/$0.50/$0.32/$0.22/$0.16, totaling $2. Latest entry counts (`Force_Last`); quota `max_per_day: 5`, blind guarantee 1/round. Exact tie: playoff head-to-head, then smaller text, then earlier receipt. Avoid padding.

# 4 Make Fun judging

The home perfumery judge picks the recipe a beginner would most want to mix this weekend. Published priority order:

1. On-subject homemade DIY perfume recreating the public-note scent; any off-topic entry loses to an on-topic recipe.
2. Clear ordered steps and simple quantities, actually mixable at home in an afternoon.
3. Faithful use of all nine public notes in their top/heart/base roles.
4. Ordinary easy-to-find ingredients and household tools; no lab gear or long maceration.
5. Distinct inspired-by idea for how the scent comes together.

First differing criterion decides unless a later difference is much larger; length alone earns nothing. Winner becomes the house's featured blend with a bounty-page note write-up.

Every call uses `z-ai/glm-5.3-flash` on OpenRouter; judge block records superbot/high reasoning. Pairwise winner plus margin 1-5; each pair in both orders, mean game score (picked: 0.5 + margin/10). Three Swiss rounds against entrants and three fixed house texts, then top-seven playoff, each pairing judged once. Ranking uses Bradley-Terry win rate. No house text contents were supplied.

# 5 Candidates

Drafting scores only, NOT live judge results: C1-C5 above, 1 weak to 5 strong, assessed in priority order without a summed score. All are recipe variants using 40 drops total. Vector order: Sicilian sweet orange/FCF bergamot/May rose/jasmine/lychee/patchouli/vetiver/vanilla/white musk. Shared ingredients: the first two essential oils; remaining notes skin-safe, alcohol-soluble fragrance oils, subject to leave-on limits.

Shared steps for 1-9: count base, heart, top drops into a 30 ml medicine cup; add perfumer's alcohol to 30 ml; stir with teaspoon; funnel into 30 ml spray bottle, cap/shake 30 seconds; rest 24 hours. Patch-test, avoid eyes, keep from flame. Candidate 10 changes the first step as stated.

1. Citrus-Rose Classic: 8/5/6/3/4/6/1/3/4. C=5/5/5/4/2. Balanced template; little distinct idea.
2. Sicilian Peel: 11/7/5/2/4/5/1/2/3. C=5/5/4/4/3. Brighter opening, but heart/base less expressive.
3. Grasse Ribbon: 6/4/10/4/4/5/1/2/4. C=5/5/4/4/3. Rose-forward; citrus/lychee recede.
4. Jasmine Window: 6/4/5/9/4/5/1/2/4. C=5/5/4/4/3. Airy floral idea; jasmine risks dominating.
5. Lychee Picnic: 7/4/4/2/12/5/1/2/3. C=5/5/3/4/4. Distinct fruit lift, weaker floral balance.
6. Patchouli Hem: 6/4/5/3/4/11/2/2/3. C=5/5/3/4/4. Earthy tailoring idea; base risks masking top.
7. Vanilla Silk: 6/4/5/3/4/5/1/8/4. C=5/5/3/4/3. Soft sweetness may blur the bright profile.
8. White Shirt: 7/4/5/3/5/5/1/2/8. C=5/5/4/4/3. Clean musk finish; less patchouli definition.
9. Lychee & Linen: 8/5/5/3/7/6/1/2/3. C=5/5/5/4/4. Juicy fruit accent, clear citrus/rose, restrained vanilla. SELECTED.
10. Split-Citrus Linen: same drops as 9. Add only heart/base first, then alcohol, then citrus. C=5/4/5/4/4. Same intended balance; extra addition stage adds friction without a supported benefit.

Winner: 9. Best estimated balance of execution, note fidelity, sourcing and a fresh idea. C4 remains 4: May rose, lychee and musk fragrance oils require shopping; sensory match and solubility are not bench-tested. Drop volume varies; 40 drops is a ratio, not a guaranteed concentration. Top up to final 30 ml, not 30 ml plus oils.

Exact winner text (695 characters, including zero internal newlines; fence and its boundary newlines excluded). Write verbatim without a trailing newline:

```text
Lychee & Linen: original Coco Mademoiselle-inspired spray, 30 ml. Use Sicilian sweet orange and non-phototoxic bergamot (FCF) essential oils; other notes: skin-safe, alcohol-soluble fragrance oils. Respect each oil's leave-on limit. 1) In a medicine cup, count 40 drops: base: patchouli 6, vetiver 1, vanilla 2, white musk 3; heart: May rose 5, jasmine 3, lychee 7; top: Sicilian sweet orange 8, bergamot 5. 2) Add perfumer's alcohol to the 30 ml mark; stir with a teaspoon. 3) Funnel into a 30 ml spray bottle, cap and shake 30 seconds. 4) Rest 24 hours. Lychee adds a juicy glint to orange and rose; low vanilla keeps patchouli crisp. Patch-test before wearing; avoid eyes and keep from flame.
```
