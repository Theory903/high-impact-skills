---
name: high-impact-self-hosted-workspace
source: ../skills/high-impact-self-hosted-workspace/SKILL.md
---
# high-impact-self-hosted-workspace (compact; full wins)
PURPOSE: build-vs-buy + safe migration email/calendar/drive/booking on own domain: deliverability, trust/threat, backup/export/exit, parallel-run, honest cost. USE: replacing Google Workspace/Microsoft 365, custom-domain mail tools, self-hosting workspace.
NOT-FOR: general security->high-impact-security; scaling->high-impact-backend-scaling; legal/regulatory advice. Bulk mail from primary domain refused here (domain reputation).
SHARED: reasoning-protocol, output-formats (../shared/).
LIM: per-service verdicts only, never bundle; default hybrid=own-domain+hosted-email, self-host low-risk/easy-exit only.
PF: [ ] dependents+worst-failure+on-call named per service EXPECT one line each
    !CAUT self-hosting moves trust (provider->you/host/DNS/patching) !=removes it; domain=portable asset, hosting=reversible.
1 build-vs-buy/service: score criticality-if-down, volume, external recipients, collaboration, compliance/retention, ops-hours, exit-cost; buy silent+expensive failure (inbox placement), build visible+recoverable (drive/booking).
2 deliverability=what providers sell: aligned SPF+DKIM+DMARC, reverse-DNS match, TLS, clean IP/domain reputation; warm-up gradual wanted-mail, watch bounces/complaints/blocklists; human|transactional|bulk separate subdomains, bulk NEVER primary domain; test-sent != inbox placement.
3 threat: you=provider (patching, spam/malware, MFA, admin, abuse, log-privacy, incidents); compromised mailbox=>domain reputation burn; inventory trust: registrar/DNS/host/backup/relay.
4 backup/export/exit BEFORE entry: restore-tested or UNK; open formats mail IMAP/mbox, calendar CalDAV/.ics, drive plain-files (permissions/history rarely export), booking CSV, DNS zone; exit-to-hosted time+cost written; no-exit=>NO-GO.
5 throwaway-subdomain test FIRST, never live domain: external major providers, auth headers, invites, sharing, mobile sync, reset, full restore.
6 migration=parallel-run: TTL lowered early, old||new, lowest-risk first, old read-only post-cutover, MX/DNS rollback rehearsed, external verify, watch loops/silent drops.
7 cost=cash+storage+backup+monitoring+domain+ops-hours(real rate)+incidents; cheaper-than-per-seat IF time=free => FAIL; control/privacy/learning may justify premium, state it.
8 NOT self-host: client-critical mail+no on-call, regulated/health/finance/legal retention/e-discovery, large-team realtime collab, bulk, untested backups, inbox=revenue -> hosted on own domain.
GATES !WARN G/APPR explicit: MX/production-DNS change; delete/cancel old provider; client/regulated/others' data in; mail/drive admin grant; weaken DMARC/auth; spend/cutover w/o written rollback. Approval names service+domain+timing+rollback.
CHK: [ ] SPF/DKIM/DMARC pass+align externally EXPECT headers observed
     [ ] restore clean-instance + export opens outside system EXPECT data readable
     [ ] server-stop drill EXPECT impact/queuing/timed-recovery known
     [ ] DMARC monitor->quarantine/reject only after reports align; warm-up weeks; parallel-run >=1 business cycle before cancel-old
SUP: high-impact-security (admin/secrets/client-data); high-impact-breaker (pre-cutover failure hunt).
OUT: Verdict/service self-host|hosted-own-domain|hybrid+reason | Trust moved from->to, on-call | Deliverability plan | Backup/export/exit+restore? | Throwaway+parallel+rollback | Honest cost cash+ops vs per-seat | Gates/residual-risk/unverified.
SRC: SKILL.md Source map (RFC 7208/6376/9989, Google sender guidelines, RFC 9051/4791/5545 > Lucas/Beyer et al./Limoncelli et al.); hierarchy shared/source-of-truth.md — verify live, cite in output.
REEL-REFINED: **Own domain, rent reputation.** Custom-domain email w/o workspace suite=lead to verify, not verdict: named tool (unverified "Mailflare", reel 29) check actual sender/data-location/export/auth/pricing/exit before recommend; verified != creator claims. Self-hosting moves trust; throwaway test, minimal admin, prove backup/export first.
