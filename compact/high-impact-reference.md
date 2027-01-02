---
name: high-impact-reference
source: ../skills/high-impact-reference/SKILL.md
---
# high-impact-reference (compact)
>NOTE full prose wins: [source](../skills/high-impact-reference/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md) [reference-sources](../shared/reference-sources.md)
PURPOSE: reference-first pattern finding all roles|skills: current best patterns official docs|papers|standards|catalogues|reputable practice; canonical extraction; compare 2-3; adapt never copy; licence|attribution; cite borrowed; flag stale|conflicting; harden anti-pattern|failure; decision record; confirm proven standard default (auth) vs diverge.
USE: starting non-trivial; architecture|design|process|playbook choice; idea hardening.
NOT-FOR: open-ended evidence question->high-impact-research; finished draft claims audit->high-impact-grounding; copying competitor implementation, adapt patterns only.
>NOTE research="what is true?"; reference="what pattern fits my forces?"; borrow shape, never text|code|assets without licence.
LIM: pattern without forces=fashion; small|reversible|well-understood -> skip search.
PF: [ ] built|decided EXPECT named; [ ] forces EXPECT scale|latency|budget|team|compliance|deadline|reversibility; [ ] search budget|deadline EXPECT set (step-1).
## NORMAL
1. frame: "How do teams like mine handle X under forces F?"; forces filter candidates.
2. source hierarchy: official docs|standards > papers|preprints+method > pattern catalogues|reference architectures > reputable practice blogs prod detail > vendor labelled > forums|social leads only; per-domain starts reference-sources.
3. recency|version: record date|version|current-tooling fit; fast areas AI frameworks|APIs|tax/company law expire months; flag undatable.
4. canonical candidate: problem|forces/context|solution shape|consequences/trade-offs|known uses|admitted failure modes; cannot state=slogan.
5. compare 2-3 minimum: force-fit|ops cost|team skill|reversibility|evidence; incl simple-thing|do-nothing when honest.
6. adapt, don't copy: restate own architecture|naming|constraints; licence|attribution check reused code|diagrams|text|data; licence UNK => idea only, say so.
7. cite borrowed claims source|date/version|link; separate source-says|I-infer|untested-here.
8. stale|conflicting: show both, weigh tier|recency|prod evidence, state followed + what changes it.
9. stop saturation|deadline first; state which.
Per-role first look (full reference-sources): CEO strategy/management journals|founder post-mortems|board governance codes -> org design|capital allocation|market entry. CTO reference architectures|standards|engineering blogs at scale|papers -> architecture|platform|build-vs-buy|tech radar. CMO platform official docs|measurement standards|growth case studies numbers -> channel playbooks|attribution|creative testing. COO operations standards|process catalogues|reliability literature -> workflow|capacity|quality. CFO accounting standards|regulator guidance|treasury/risk frameworks -> controls|forecasting|working capital. CPO product practice|UX research repositories|platform HIGs -> discovery|roadmapping|onboarding. CHRO employment law|org-design research|compensation surveys -> hiring|levelling|performance. Engineering official docs|RFCs/standards|pattern catalogues|papers|post-mortems -> APIs|data|queues|caching|security. Product research repositories|analytics references|experiment literature -> funnels|pricing pages|retention. Design platform guidelines|accessibility standards|pattern libraries -> navigation|forms|empty/error states. Data/ML papers|benchmark suites|dataset cards|reproducibility checklists -> modelling|evals|feature pipelines. Marketing ad/search platform docs|SEO references|consent/privacy guidance -> campaigns|landing pages|lifecycle email. Sales CRM/vendor playbooks labelled|negotiation research -> pipeline|qualification|pricing calls. Finance (CFA/CA/CS) CFA Institute|ICAI/Ind AS|Companies Act|MCA -> valuation|audit|compliance calendars. Decision owner owns search; support checks forces|failure modes, not taste.
Hardening: 1 pattern match known? none=novelty, higher evidence bar. 2 anti-pattern domain check: known failure shape new name? 3 documented failures post-mortems|limitations|"when not to use": forces trigger? 4 spike smallest kill-test load/data shape|behaviour|unit cost, time-boxed, must be able fail. 5 decision record one page problem|forces|candidates|chosen+adaptation|consequences|sources|revisit trigger.
Query recipes adapt current year|version: architecture "<problem>" reference architecture; "<pattern> vs <pattern>" trade-offs; site:<vendor docs> <feature> limits. Papers "<technique>" benchmark; "<method>" limitations; arXiv|ACM|IEEE title, citations forward. Practice "<company> engineering" <system> postmortem; "<pattern>" "when not to use"; "<tool>" migration guide. Design "<component>" pattern accessibility; platform guideline+component. Business "<playbook>" case study numbers; "<metric>" definition standard; regulator|standard body+topic. Failure-first "<pattern>" failed; "<approach>" anti-pattern; "<tool>" outage postmortem.
!CAUT always 1 failure-first query; success-only=marketing.
## GATES
pay papers|reports|datasets|database access -> G/APPR:owner.
!WARN reuse code|text|diagrams|data licence UNK|restrictive -> G/APPR:owner, default idea-only.
adopt pattern changing spend|architecture|compliance|client-facing beyond agreed scope -> G/APPR:owner. Send findings client final advice, esp finance|tax|legal|medical -> G/APPR:owner.
## CHK
CHK: [ ] candidates EXPECT canonical+forces; [ ] compared EXPECT 2-3 OR stated reason not; [ ] dates|versions EXPECT recorded, stale flagged not silently used; [ ] licence|attribution EXPECT checked reused; [ ] failure-first search EXPECT run+findings addressed; [ ] borrowed EXPECT cited, inference|untested labelled; [ ] decision record EXPECT written+revisit trigger.
SUP: high-impact-research=world evidence; high-impact-grounding=draft borrowed claims audit; high-impact-breaker=pre-mortem|kill criteria; high-impact-system-design-hardcore=capacity|consistency; high-impact-grilling=forces|outcome contested|unmeasurable; high-impact-unique-algorithm=deliberate divergence standard.
OUT: Decision(pattern adapted how, 1-2 sentences); Problem+forces; Candidates(pattern|source tier,date|force-fit|cost/risk); Anti-pattern+failure check(result); Adaptation(context changes, licence|attribution); Stale/conflicting(flagged, weighing); Spike(kill-test|time-box|pass/fail); Sources(cited links+accessed dates); Next(decision record location, revisit trigger).
