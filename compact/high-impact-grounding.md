---
name: high-impact-grounding
source: ../skills/high-impact-grounding/SKILL.md
---
# high-impact-grounding (compact; full wins)
PURPOSE: verify outputs load-bearing claims retrieved evidence, quote/paraphrase, date/source/author, numeric recompute, identifier exactness, uncertainty labels, claim-source audit. USE check draft/report/email/AI text pre-publish/send.
NOT-FOR: research itself->high-impact-research; client-email craft/send decision->high-impact-writing; RAG metrics->high-impact-rag-evals; code correctness->high-impact-quality.
SHARED: reasoning-protocol, output-formats, source-of-truth (hierarchy|strength|enforcement), fast-cheap-routing gates (../shared/).
LIM: depth=stakes cost-if-wrong private|client|public|sent; load-bearing first, verifying adjectives wrong-number ships=theatre.
PF: [ ] stakes+load-bearing claims reader acts/repeats extracted EXPECT verify those first
1 G/EVID claim grounded ONLY specific source in hand document/record/measurement/page opened; memory/plausibility/common-knowledge !=evidence.
2 quotes verbatim character-for-character omissions marked OR not quotes; paraphrase never strengthen/soften/sharpen, source hedged=>paraphrase hedges.
3 date/source/author capacity checked; old stat/vendor marketing/anonymous weight differs, text never present more.
4 recompute numbers arithmetic/units/denominators/base-rates/percentage-points vs percent; text number=source number period+population claimed.
5 !CAUT identifiers copied never recalled names/URLs/emails/account-order/dates/titles character-for-character; plausible memory identifier=defect.
6 uncertainty label verified(evidence)|observed(sampled/anecdotal)|assumed(belief/analogy)|unknown; external claims + strength verified|plausible|unproven by tier (source-of-truth); assumption never confident voice verified.
7 refuse fill gaps: "not verified"/"no source found" in place, !=invented smoothing.
8 checker (≠author) verifies citation EXISTS+supports sentence: resolves, work as named author|date|edition|DOI|page|quote real none invented, tier as claimed, passage contains claim; real link lacking claim=ungrounded; fail=downgrade|cut.
9 hunt AI tells invented citations, blended sources, correlation->causation upgrade, precise numbers no provenance.
10 audit trail claim->source->verdict supported|unsupported|contradicted|unverifiable, re-checkable w/o redo.
11 fix downgrade !=decorate: unsupported remove|hedge evidence-match|research; "reportedly"/vague attribution nobody made=laundering.
12 ENFORCE: volatile prices|APIs|law|policy|versions re-verified live+dated OR unproven; thin|contested+counter-evidence shown + what-changes-verdict; high-stakes+unsupported load-bearing -> verdict NOT SAFE, grill owner OR SUP high-impact-research; ship-anyway approval names claims.
GATES !WARN G/APPR explicit: publish/send unsupported load-bearing claims approval names claims; quote private messages/client/personal leaving workspace; override contradicted verdict convenient/expected/promised.
CHK: [ ] audit table every load-bearing row, supported/unsupported/contradicted counted
     [ ] identifiers spot character-for-character, URLs resolve cited page
     [ ] citations exist as cited (no invented DOI|quote|page|edition) + passage supports sentence; tier+strength/claim
     [ ] numbers independent source inputs !=draft intermediates
     [ ] uncertainty labels survive final text reader-visible, !=audit only
SUP: high-impact-research (evidence gather); high-impact-rag-evals (retrieval quality); high-impact-quality (code artefact); high-impact-marketing-hardcore (marketing economics); high-impact-grilling (premise survival).
OUT: Verdict safe publish/send|safe after fixes|not safe+why | Audit claim|source(tier)|strength|verdict|fix | Numbers recomputed units/denominators | Identifiers confirmed character-for-character | Uncertainty observed/assumed/unknown | Gaps unverified+what verifies | Next publish|fix|research.
SRC: SKILL.md Source map (shared/source-of-truth primary; Crossref/W3C PROV-O > Booth-et-al/Bergstrom-West/Huff > Walters-Wilder/Ji-et-al); hierarchy shared/source-of-truth.md — verify live, cite in output.
EX: pitch "cuts costs 40%, 10k users" -> 40%=1 pilot no denominator, users=signups not actives; relabel source/date/strength or cut pre-send; BAD keep wording, arithmetic ok. OUT verdict|claim audit|recomputed|identifiers|uncertainty|gaps|next.
REEL-REFINED: Separate verified facts, attributed claims and invented numbers in every deliverable; arithmetic being correct does not evidence a business. Re-verify stars/licences/programme terms at use time; they drift.
REEL43: state whose number (entity vs partner share, gross/net, denominator/period); mixed scopes fabricate trends from real numbers.
