# Quality gate

Inspect every rendered slide when possible, then fix and rerender. For each category mark pass, fail or not verified. A critical failure blocks a claim that the deck is finished.

1. Message: headline communicates a takeaway; slide supports narrative; audience can find the key point quickly.
2. Evidence: facts and numbers match sources; arithmetic reconciles; estimates and scenarios are labeled; source details are accessible; no invented facts.
3. Composition: aligned elements, coherent margins, intentional whitespace, consistent hierarchy; no overlaps except deliberate layering, no clipped elements or unintended off-slide content.
4. Typography: readable at actual display size; consistent scale and weights; no missing glyphs or unexpected substitutions; body and captions not shrunk to conceal overflow.
5. Visuals: relevant, clear crop, suitable resolution, appropriate usage rights; chart labels and units legible; accessible color contrast and non-color distinctions where needed.
6. Cohesion: one visual system, purposeful variation, brand compliance and logical transitions.
7. Delivery: requested slide count, aspect ratio and output format; PPTX editability where required; working links or HTML behavior if applicable; correct exported page count; no placeholders unless explicitly disclosed.

Test prompts for skill development: one-slide economics dashboard with supplied data; five-slide product launch concept with a reference; redesign an existing academic deck without changing facts; a non-slide request that should not invoke this skill. Compare against a baseline without the skill; do not assume the skill improves output until tested.

## Image-led QA
Verify subject scale, intentional crop, sufficient effective resolution, negative space, legible overlay contrast and asset provenance. Do not treat image presence as visual quality. For PPTX run the optional structural checker and the chosen engine’s validation; review actual rendered slides. Do not claim the checker detects text overflow or overlaps.
