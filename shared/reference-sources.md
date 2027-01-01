# Reference sources — where current best patterns live

Curated starting points for
[high-impact-reference](../skills/high-impact-reference/SKILL.md).
Names and well-known domains only; verify the exact page, version
and date when you use one — sources move, docs version, and a
remembered URL is not a citation. Prefer the source itself over
any summary of it, including this file.

## Source hierarchy (all domains)

1. **Official documentation and standards** — the tool, platform,
   regulator or standards body speaking for itself.
2. **Research papers** — peer-reviewed first; preprints (arXiv)
   with method and limitations shown, labelled as preprints.
3. **Pattern catalogues and reference architectures** — curated,
   named patterns with forces and consequences.
4. **Reputable practice writing** — engineering/practice blogs with
   production detail, numbers and admitted failures.
5. **Vendor material** — useful for capability and limits; label
   the incentive, never treat as neutral evidence.
6. **Forums, Q&A, social posts** — leads back to tiers 1–4 only.

Verification cautions: check date and version; check whether
guidance targets your version/region/plan; two pages copying one
source are one source; benchmark claims need method, dataset and
date; licence-check anything you reuse.

## Engineering and architecture

- Official docs for your stack (language, framework, database,
  cloud) — limits and quotas pages especially.
- IETF RFCs (rfc-editor.org) for protocols; W3C for web standards;
  OWASP for application security patterns and cheat sheets.
- Pattern catalogues: Gang of Four design patterns (book),
  Martin Fowler's site (martinfowler.com) for architecture and
  refactoring patterns, microservices.io pattern catalogue,
  AWS/Azure/Google architecture centres for reference architectures
  (vendor-labelled).
- Papers: arXiv (cs.*), ACM Digital Library, IEEE Xplore,
  USENIX and ACM conference proceedings for systems work.
- Practice: engineering blogs of companies running the pattern at
  scale (search "<company> engineering <system>"), public
  post-mortems and incident reports, SRE literature (Google SRE
  books are published free online).

## AI / ML / data

- Papers: arXiv (cs.CL, cs.LG, cs.AI), NeurIPS/ICML/ICLR/ACL
  proceedings; follow citations forward to corrections.
- Model and dataset cards on the model hub you use; benchmark
  suites with published method (check contamination and date).
- Official framework docs (your ML/LLM stack) for current APIs;
  vendor research blogs labelled as vendor material.
- Reproducibility: dataset documentation standards, experiment
  tracking practice, eval methodology papers over leaderboard posts.

## Product and design

- Platform human interface guidelines (Apple HIG, Material Design)
  for component and interaction patterns.
- WCAG (W3C) for accessibility requirements — standard, not taste.
- UX research repositories and pattern libraries (e.g. Nielsen
  Norman Group articles) — check study date and sample.
- Analytics/experimentation literature from practitioners with
  published methods; vendor blogs labelled.

## Marketing, SEO, growth

- Official platform docs: Google Search Central for SEO,
  Google Ads and Meta business help centres for campaign mechanics
  and policy — policy pages outrank guru content.
- Measurement standards and consent guidance from regulators
  (privacy/consent law in your region) before any tracking pattern.
- Case studies only with baseline, timeframe and denominator;
  otherwise treat as advertising.

## Sales and GTM

- CRM and sales-tool vendor playbooks (labelled vendor material),
  qualification frameworks from their originators where possible.
- Negotiation and pricing research from academic/business-school
  sources; practitioner books treated as opinion with experience.

## Finance — CFA / CA / CS

- CFA Institute curriculum and standards of practice material for
  investment analysis and ethics framing. Not investment advice.
- ICAI publications, Ind AS standards, and Indian tax authority
  (Income Tax Department, GST portal) notifications for CA-domain
  patterns. Verify current law and rates at source, every time.
- Companies Act text and Ministry of Corporate Affairs (MCA)
  circulars/notifications for CS-domain compliance. Verify current
  amendments; summaries lag the law.
- Regulator sites generally (SEBI, RBI for Indian finance) outrank
  commentary. This file is a map, not advice.

## Leadership roles — CEO / CTO / CMO / COO / CFO / CPO / CHRO

- Strategy and management: Harvard Business Review and MIT Sloan
  Management Review (labelled practitioner literature), company
  post-mortems and shareholder letters as primary sources.
- Governance: applicable corporate governance codes and regulator
  guidance for your jurisdiction.
- Operations/reliability: SRE and quality literature, ISO
  standards where adopted (check edition).
- People: employment law sources for your jurisdiction first,
  then org-design and compensation research with sample shown.
- Technology leadership: architecture references above, plus
  technology radar style publications (labelled opinion).

## How to use this file

1. Start at the highest tier that can answer; drop a tier only
   when the higher one is silent, and say so.
2. Record source, date/version and accessed date for every
   borrowed pattern claim.
3. Run one failure-first search per decision (anti-pattern,
   post-mortem, "when not to use").
4. If a source here has moved or changed, fix this file in the
   same change — stale maps mislead quietly.
