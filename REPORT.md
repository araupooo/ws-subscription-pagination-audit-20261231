# WebSocket Subscription Lifecycle and Pagination Audit

Primary sources: XRPL subscribe https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/subscription-methods/subscribe ; account_tx https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/account-methods/account_tx ; ledger_data https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/ledger-methods/ledger_data

Findings: subscriptions are per-connection state (ledger, transactions, validations, peer_status, consensus, manifests streams); unsubscribe removes streams; unknown streams must be rejected without corrupting state. Marker pagination (account_tx/ledger_data) terminates when no marker is returned; clients must detect marker loops, unterminated sequences, duplicates, and ledger gaps, and bound page size/count against DoS. Reconnect must resubscribe and backfill from last validated ledger, deduplicating by hash.

Cases in check_ws.py: subscribe_ok, unknown_stream_rejected, unsubscribe_ok, pagination_terminates, marker_loop_detected, unterminated_detected, duplicate_detected, gap_detected. Limitations: synthetic state-machine model, no live server tested. Reproduce: python3 check_ws.py
