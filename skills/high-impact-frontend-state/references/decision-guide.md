# Replay races and preserve user intent

## STATE-A · Two requests complete out of order
Open tenant A and delay its response. Switch to B, load B, then release A. Assert B remains visible, A never appears in B’s cache, loading state settles and subscriptions have switched. Key remote state by principal, tenant, resource and query parameters. Abort obsolete reads where supported and guard commits against a stale identity or request generation. Clearing the cache alone can allow late writes back into it.

## STATE-B · Two writes overlap
An edit changes a row from A to B, then to C. C succeeds and the earlier B fails. Restoring a whole-list snapshot loses C and unrelated edits. Serialize changes per record, use server version preconditions or reconcile pending operations against the newest authoritative version. Test reversed completions and a conflict. Where a timeout leaves the effect unknown, fetch status or reuse the provider's supported operation key. Cancelling the browser request does not undo a server write.

## STATE-C · Choose ownership
For a search page, keep applied shareable filters in the URL, temporary text in the input and fetched results in the existing loader or query cache. Derive counts only from complete data or server totals. Reset page position on filter change. Keep an unsaved draft across a failed save and deliberate rerenders, clear it on successful submission or deliberate discard, and isolate it on identity change. Add a client store only for a demonstrated cross-route client workflow. Test back, refresh, reconnect, two tabs and deleted records where relevant.
