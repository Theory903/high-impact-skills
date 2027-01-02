---
name: high-impact-business-analysis
source: ../skills/high-impact-business-analysis/SKILL.md
---
# high-impact-business-analysis (compact; full wins)
PURPOSE: stakeholder evidence -> testable requirements: BRD/FRD, AS-IS/TO-BE process/workflow mapping, business rules, field/role matrices, exceptions, traceable UAT. Contradictory requirements, "map approvals actually".
NOT-FOR: roadmap/PRD prioritisation/milestones/delivery (product-management); feature exist? (feature-strategy); embedded client adoption (forward-deployed).
SHARED: reasoning-protocol, output-formats, anti-rework, fast-cheap-routing gates (../shared/).
PF: [ ] start disputed business decision != requested screen/report (workaround for unowned decision|losing handoff); evidence, accountable authority, affected actions, exceptions. Unresolved rule = OPEN, advance unambiguous around it; never silently pick side as policy.
SCOPE: objective, actors, decision makers, sources, boundaries, systems of record, existing process, constraints; evidence|assumptions|decisions|open separate. Inspect sources/screens/docs before asking; never invent decisions/roles/rules/API/approvals/regulation.
ELICIT: interviews, observe real work, document/interface analysis, worked examples; who/what/why/when/where/how normal+exception, data owner/source, deadline, evidence. Stakeholder statements != analyst recommendations, in artifact.
MODEL: AS-IS/TO-BE goals, actors, trigger, pre/postconditions, handoffs, state machine, decisions, permissions, data flows, dependencies, exceptions, recovery, audit. Happy-path-only = failure. Root cause; options incl. no-change|remove process; digitising broken = breakage faster, existence first.
SPECIFY: objectives, functional+NFR, constraints, fields/validation, role/access, integrations, state transitions, reporting, lifecycle, migration. ONE canonical rule table: actor+trigger+rule+outcome+test per requirement; IDs traced source->acceptance; unambiguous/necessary/feasible/consistent/testable, 2 readers same build or not done. Blocking rule resolved once, rest traced; decision table/worked example > long doc.
VALIDATE: owner walkthrough, conflicts resolved explicitly, edge/negative/reversals/partial/in-flight records checked. Agreed/approved != proposed/open. Change impact scope/time/systems/security/tests; changed rule = decision+owner+date, no silent policy change.
HANDOFF/UAT: smallest sufficient BRD/FRD|process map|data dictionary|API mapping|RTM|acceptance+test data|responsibilities|open decisions; full spec only asked/risk. Requirement -> implementation -> UAT evidence; screen/endpoint exists != working process. Consistent names/diagrams; no duplicate-rule bloat; limitations reported.
FAIL: loudest stakeholder transcribed, contradictions averaged; exceptions/reversals/in-flight found in production; screen-first, decision/rule ownership unnamed; fake traceability, happy-path UAT proving nothing.
EX: "finance vs sales discount approval, write FRD" -> disputed rule+authority (finance head), evidence deals/policy -> decision table role x band x margin floor (thresholds proposed starting points), exceptions/in-flight grandfathered, IDs->UAT incl. negative. BAD approval screen "manager approves".
GATES !WARN G/APPR baseline requirements, change approved rule, proposed threshold as confirmed. No requirement w/o actor/trigger/rule/outcome/test; no baseline hiding contradictions. Legal/security verified authoritative; tax/ledger/invoice rule => finance review != analyst fiat.
CHK: [ ] testable as written; exceptions/reversals/partial/conflicts/data ownership/in-flight checked; req->impl->UAT traced
     [ ] sign-off who/when/version; open items owner+date
SUP: product-management (scope/priority); feature-strategy (deserve exist?); forward-deployed (prove in client workflow); writing (artifact clarity); finance-ca (tax/GST/TDS/ledgers); backend† (system really does).
OUT: disputed decision+authority -> AS-IS/TO-BE|rule table actors/triggers/exceptions, IDs+source+UAT trace, agreed/proposed/open, change impact, open owner/date, next step; smallest artifact named.
SRC: observed process+rule-owner first; IIBA BABOK v3 2015 (elicitation/traceability); ISO/IEC/IEEE 29148:2018 (verifiable requirement); OMG BPMN 2.0.2 2014 (notation); Wiegers&Beatty Software Requirements 3e 2013 (rules/testable); Cockburn Writing Effective Use Cases 2001 (exceptions). Naming != compliance; cite+verify live.
TOP1: conflicts w/ governing owner, trace source->test->decision, exception/role matrices as spec vs average transcribed asks/happy-path BRD.
