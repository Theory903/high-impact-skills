---
name: high-impact-self-hosted-workspace
description: Build-vs-buy and safe migration for email, calendar, drive and booking on your own domain — deliverability, trust/threat model, backup/export/exit, parallel-run cutover, honest cost. Use when replacing Google Workspace/Microsoft 365, evaluating a custom-domain mail tool, or self-hosting workspace services. Not for general security review, use high-impact-security; not for scaling/performance, use high-impact-backend-scaling; not for legal/regulatory advice. Bulk mail from the primary domain is refused here — domain reputation is this skill's call.
---

# High-Impact Self-Hosted Workspace

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Decide per service, never as a bundle: email is a reputation business, calendar/drive are
sync-and-sharing, booking is a public form. Name dependents, worst plausible failure, and
on-call owner. Self-hosting does not remove trust; it moves it — to you, your host, DNS and
patching discipline. The domain is the portable asset; where services run is reversible.
Default: hybrid — own domain + hosted email, self-host only low-risk, easy-exit services.

## Working rules

1. **Build-vs-buy per service.** Score criticality if down a day, volume, external
   recipients, collaboration, compliance/retention, ops hours, exit cost. Buy where failure
   is silent and expensive (inbox placement); build where visible and recoverable (drive,
   booking).
2. **Deliverability is what paid providers sell.** Sending is easy; being accepted is the
   work. Require aligned SPF, DKIM, DMARC, matching reverse DNS, TLS, clean IP/domain
   reputation. Warm up gradually with wanted mail; watch bounces, complaints, blocklists.
   Separate human/transactional/bulk streams by subdomain; never bulk-send from the primary
   domain. "Test mail sent" proves nothing about spam-folder placement.
3. **You are now the provider.** Patching, spam/malware filtering, MFA, admin protection,
   abuse handling, log privacy, incident response: yours. One compromised mailbox can burn
   the domain's reputation everywhere. Inventory remaining trust: registrar, DNS, server
   host, backup storage, any relay.
4. **Prove backup, export, exit before entry.** Backups are unproven until restore is
   tested. Open formats: mail IMAP/mbox, calendar CalDAV/.ics, drive plain files
   (permissions/history rarely export), booking CSV, DNS zone. Write the exit back to hosted,
   with time/cost, before migrating in. No exit, no migration.
5. **Throwaway-subdomain test first.** Disposable subdomain, never the live domain. Exchange
   mail with major providers; check authentication headers, invites, sharing links, mobile
   sync, password reset, full restore. Reputation damage there is free; on the primary
   domain it can take weeks to repair.
6. **Migration is a parallel run, not a switch.** Lower DNS TTLs early, old and new side by
   side, lowest-risk first, old system read-only after cutover, MX/DNS rollback rehearsed.
   Verify with external accounts; watch forwarding loops and silently dropped mail.
7. **Cost honesty.** Total = server + storage + backups + monitoring + domain + ops hours
   at a real rate + incidents. "Cheaper than per-seat" usually prices your time at zero.
   Control/privacy/learning may justify paying more — say so, don't claim savings.
8. **When NOT to self-host.** Client-critical mail, no on-call cover; regulated/health/
   finance/legal data needing retention/e-discovery; large-team real-time collaboration;
   bulk marketing; untested backups; inbox placement is revenue. Keep hosted service on
   your own domain — identity and exit stay yours.

## Gates — stop and get explicit approval

MX/production DNS changes; deleting/cancelling old provider; migrating client/regulated/
others' data in; granting mail/drive admin; weakening DMARC/authentication to "fix"
delivery; spend/cutover without written rollback. Approval names service/domain/timing/
rollback — vague "go ahead" covers nothing broader.

## Verification

SPF/DKIM/DMARC pass/align externally; clean-instance restore, data opens; export opened
outside system; server stopped — impact/queuing/timed recovery observed; residual risk stated.

## Bring in support

Router approval gates apply (merge, publish, spend, client contact, access, data).

| Support skill | Call it when |
|---|---|
| high-impact-security | Admin access, secrets, client-data exposure |
| high-impact-breaker | Adversarial failure hunting pre-cutover |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official/standards first: RFC 7208 (SPF), RFC 6376 (DKIM) and RFC 9989 (DMARC, obsoleting RFC 7489) — mail authentication and alignment decisions; Google *Email sender guidelines* (support.google.com) — what a major receiver actually requires for delivery, re-verified live because provider policy moves; RFC 9051 (IMAP), RFC 4791 (CalDAV) and RFC 5545 (iCalendar) — whether mail/calendar export and sync are genuinely open-format exit paths. Books: Michael W. Lucas, *Run Your Own Mail Server* (2024) — the operational reality of running mail yourself; Betsy Beyer et al., eds., *Site Reliability Engineering* (2016) — on-call, backup/restore and reliability cost of being the provider; Thomas A. Limoncelli, Christina J. Hogan & Strata R. Chalup, *The Practice of System and Network Administration* (2017) — service operations burden priced into build-vs-buy. No paper tier is claimed: deliverability is decided by current RFCs plus receiver policy and your own throwaway-subdomain tests, not literature.

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Verdict per service: self-host / hosted-on-own-domain / hybrid — reason each
Trust moved: from whom, to whom; on-call owner
Deliverability: SPF/DKIM/DMARC/reputation/warm-up (email)
Backup/export/exit: formats, restore tested?, exit time+cost
Migration: throwaway test, parallel run, rollback
Honest cost: cash + ops hours vs hosted per-seat
Gates / residual risk: approvals needed; unverified items
```

## Failure modes

| Failure | Mechanism | Counter-move |
|---|---|---|
| Silent spam-foldering | Sends fine, lands in spam, deals die | Seed checks, DMARC reports, warm-up, per-stream subdomains |
| Reputation burn | Compromised mailbox/bulk blast poisons domain | MFA, sending limits, bulk never on primary domain |
| Backup theatre | Backups run, restore untested, proprietary format | Restore drill; open exports verified elsewhere |
| Cutover mail loss | MX flipped at high TTL, old cancelled same day | Lower TTL, parallel run, old read-only, rehearsed rollback |
| Free-time accounting | Server cheap, ops hours ignored | Price ops hours; name control/privacy benefit honestly |
| Bundle thinking | Everything moves together, one failure takes all | Per-service verdicts, hybrid default |

## Worked mini-example

Solo founder drops a paid suite for one server. Verdict: booking/drive self-host (visible
failure, easy export); calendar after invite/sync tests; email hosted on own domain —
client mail is revenue, no on-call cover, inbox placement is what the fee buys. Throwaway
subdomain two weeks, restore drilled, migrate, old suite read-only a month. Cash saved is
small once ops count; gains are control/portability. Own domain, rent riskiest service.

## Checklist with pass/fail criteria

- [ ] Per-service verdict. PASS: decided separately. FAIL: "move everything."
- [ ] Deliverability. PASS: alignment/warm-up/streams/external checks named. FAIL: "test sent."
- [ ] Exit proven. PASS: export opened elsewhere, restore drilled. FAIL: backup job only.
- [ ] Throwaway test. PASS: disposable subdomain, external providers, failure drill.
  FAIL: first test on live domain.
- [ ] Parallel run. PASS: TTL lowered, staged, old read-only, rollback written.
  FAIL: single MX flip, old cancelled same day.
- [ ] Honest cost. PASS: cash + ops hours vs hosted. FAIL: server vs per-seat only.

## Thresholds — starting points, not benchmarks

DMARC monitor-only first; quarantine/reject after reports show senders aligned. Warm-up
weeks with wanted mail, not days with blasts. Parallel run ≥ one business cycle before
cancelling old provider. Define acceptable data-loss/downtime per service first.

## Anti-patterns

- **Domain = self-hosting:** identity ownership confused with running servers.
- **Tool-first migration:** shiny tool before verdict, threat model, exit.
- **Weakening authentication to fix delivery:** hides fault, invites spoofing.
- **One server for everything:** shared failure, shared compromise.
- **Cancelling old provider at cutover:** rollback and archive deleted together.

## Reel-refined rules: own the domain, rent the reputation

- **Custom-domain email without a workspace suite** is a lead to verify, not a verdict:
  any named tool (e.g. unverified "Mailflare" lead, reel item 29) needs checking — actual
  sender, data location, export, authentication, pricing, exit — before recommendation.
  Separate verified facts from creator claims.
- **Self-hosting moves trust.** Deliverability (SPF/DKIM/DMARC, reputation, warm-up) is
  what providers sell; throwaway-subdomain test, minimal admin, proven backup/export first.
