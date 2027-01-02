---
name: high-impact-design-taste
description: Make distinctive, restrained design choices and critique visual work against competitors. Use when judging landing pages, UI polish, visual hierarchy/spacing, or reviewing screenshots — including a page that looks like every AI template. Not for naming, hooks, or generating the non-average idea itself (high-impact-antialgorithm), accessibility audits, design systems engineering, or copying a competitor's look.
---

# High-Impact Design Taste

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Decide what the design must prove before judging how it looks:

1. **Trust** — a stranger must believe this is real and competent.
2. **Difference** — a buyer must remember this over alternatives.
3. **Clarity** — a user must understand the offer or task instantly.
4. **Delight** — the experience itself is part of the product.

Rank them for this project. Most early products need clarity first, trust second, difference third. Choosing delight first is how pages become beautiful and incomprehensible. Write the ranking down; every later critique refers back to it.

## Working rules

### Escape the average first idea

For names, slogans, hooks, layouts, and visual concepts:

1. **Name the average first idea** — the one anyone (or any model) would produce instantly: the gradient hero, the three feature cards, the pun name, the stock-photo smile.
2. **Discard it deliberately.** Say why it is average: it fits every competitor, so it identifies none.
3. **Replace it for a project-specific reason** — something true of this product, audience, place, material, or constraint that a competitor could not honestly copy.
4. Test the replacement: if swapping in a rival's logo still works, it is not specific enough yet.

### Restraint as a feature

- One strong idea per surface. Two competing focal points means none.
- Limit the palette, typefaces, and corner radii; repetition reads as confidence, variety reads as indecision.
- Whitespace is a decision, not leftover space. Protect it when stakeholders ask to "fill the gap".
- Remove before adding: if an element's job cannot be stated in one sentence, cut it and see if anything breaks.
- Motion must explain or confirm, never merely decorate. Respect reduced-motion settings.
- Consistency beats novelty inside a product; save invention for the moments users remember: first run, success, empty states.

### Screenshot critique loop

Work from screenshots of the real rendered surface, not intentions:

1. Capture at the sizes users actually use, including a small phone.
2. First five seconds: what is this, who is it for, what do I do? If any answer is unclear, that is the top finding.
3. Squint test: blur or shrink the screenshot. Hierarchy should survive — headline, proof, action, in that order.
4. Scan for craft faults: misaligned edges, orphaned words, cramped touch targets, low contrast, inconsistent spacing rhythm.
5. List fixes by impact, change the top few, re-screenshot, compare side by side. Keep the before/after pair as evidence.
6. Repeat until remaining faults are taste calls, then say so and stop; endless polish is avoidance wearing a nicer outfit.

### Competitor test

- Screenshot the three closest competitors at the same size.
- Cover logos and names. Can a viewer tell which is ours, and why?
- Note what everyone does (table stakes — match it) versus what nobody does (candidate difference — verify it is an opportunity, not a warning).
- Never copy a competitor's distinctive assets, copy, or layout signatures. Borrow category conventions; own the specifics.
- If ours looks more generic than the set, the average-first-idea step was skipped. Go back, not forward.

### Typography and copy in design

- Headlines carry the argument; subheads carry the proof. Swap any headline that could sit on a rival's page unchanged.
- Set type for reading: line length, line height, and contrast before font personality.
- Buttons say what happens next ("Start pilot", not "Submit").

## Gates

- No design sign-off from mockups alone when a rendered version exists.
- No contrast, target-size, or readability regression for style.
- No stock imagery that contradicts the product's actual users or place.
- No rebrand recommendation without stating what existing recognition would be lost and why the trade is worth it.

## Verification

- Before/after screenshots at identical sizes for every claimed fix.
- Five-second test repeated on the new version, ideally with someone who has not seen it.
- Competitor set re-checked: still distinguishable with logos covered?
- Accessibility spot checks recorded: contrast ratios, focus states, target sizes — measured, not eyeballed.
- List what was intentionally left plain, so restraint is not later mistaken for unfinished work.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-antialgorithm | Idea itself is generic |
| high-impact-frontend-ui | Implementation of the critique |

## Worked example (hypothetical)

Input: landing page with gradient hero, three identical feature cards, and a vague "AI-powered platform" headline. Decision: ranked job is trust for a named buyer, so cut decoration, make the specific outcome the headline, show one real product screenshot, and keep one accent colour; compare before/after screenshots at identical sizes. Bad: add animation and more badges. Output shape: verdict first, findings by impact with screenshot references, discarded average idea and replacement, not-checked list.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: W3C, *Web Content Accessibility Guidelines (WCAG) 2.2* (w3.org) — contrast, target-size and focus floors that taste may not trade away; Nielsen Norman Group, "10 Usability Heuristics for User Interface Design" (nngroup.com) — the critique checklist for clarity and consistency faults. Books: Don Norman, *The Design of Everyday Things* (revised ed., 2013) — affordances, signifiers and feedback behind hierarchy judgements; Steve Krug, *Don't Make Me Think, Revisited* (2014) — scanning behaviour and the five-second clarity test; Josef Müller-Brockmann, *Grid Systems in Graphic Design* (1981) — grid, alignment and spacing rhythm; Ellen Lupton, *Thinking with Type* (2nd ed., 2010) — typographic hierarchy, measure and leading decisions. Papers: Gitte Lindgaard et al., "Attention web designers: You have 50 milliseconds to make a good first impression!" (*Behaviour & Information Technology*, 2006) — first-impression appeal judgements form almost instantly, so the screenshot test is load-bearing; Noam Tractinsky, A. S. Katz & D. Ikar, "What is beautiful is usable" (*Interacting with Computers*, 2000) — perceived beauty inflates perceived usability, a bias to discount in critique.

## Output format

Audit/decision format: lead with the ranked design job and the verdict, then findings ordered by impact with screenshot references, the discarded average idea and its project-specific replacement, and what was not checked.

## Reel-refined rules: restraint stack

- **One taste skill, not seven.** Stack: one taste/redline skill + DESIGN.md (project taste file) + one component system + one motion library + screenshot-and-critique loop. Extra taste repos create aesthetic conflict and perf/a11y cost.
- Justified-different beats different: replacement ideas cite a project-specific detail (see antialgorithm).
- **Palette sampled from source, not invented (reel 44).** When a page is built around film, photography, or a product, sample colours from the source frames/assets themselves and interpolate background/text contrast per scene; an invented palette beside real imagery reads as a sticker, a sampled one reads as one world. Record the sampled values in DESIGN.md so they survive the session.
- **Translate adjectives into directives before building (reel 46).** "Premium/modern/clean" tells a model nothing — it returns the average (purple gradient, emoji, three cards). Convert every taste adjective into named system terms with values in DESIGN.md first:

  | Adjective | Directives to specify |
  |---|---|
  | Premium | Visual hierarchy (one focal point), 12-column grid, explicit type scale, one accent colour, generous whitespace |
  | Modern | Current platform patterns, restrained radius/shadow, system type or one grotesque, dark/light decided deliberately |
  | Clean | Fewer elements, alignment grid visible in spacing rhythm, limited palette/typefaces, no decorative gradients |
  | Bold | Scale contrast, one saturated accent, oversized type — not more colours or effects |
  | Playful | Rounded radii, springy micro-interactions, illustration voice — with hierarchy intact |

  No adjective ships untranslated: if a directive cannot be checked in a screenshot, it is not yet a directive.
