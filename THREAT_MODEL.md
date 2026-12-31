# Threat Model

| Threat | Mitigation | Case |
|---|---|---|
| Subscription flooding / unknown streams | Validate stream names, cap subscriptions per connection | unknown_stream_rejected |
| Marker loop DoS | Detect repeated markers, bound pages | marker_loop_detected |
| Silent data loss on reconnect | Backfill from last validated ledger, gap detection | gap_detected, unterminated_detected |
| Duplicate processing | Dedupe by hash/sequence | duplicate_detected |
| Oversized pages | Enforce limit bounds, timeouts | REPORT.md |
