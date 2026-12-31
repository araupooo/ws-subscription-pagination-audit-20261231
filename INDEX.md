# Claim-to-Evidence Index

| Claim | Primary source | Case ID | Log line |
|---|---|---|---|
| Subscribe/unsubscribe lifecycle | https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/subscription-methods/subscribe | subscribe_ok, unsubscribe_ok | logs/run.log lines 1,3 |
| Unknown stream rejected | REPORT.md | unknown_stream_rejected | logs/run.log line 2 |
| Marker pagination terminates | https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/account-methods/account_tx | pagination_terminates | logs/run.log line 4 |
| ledger_data limit clamped and marker pagination | https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/ledger-methods/ledger_data | ledger_data_limit_clamped, ledger_data_marker_pagination | logs/run.log lines 9,11 |
| book_offers limit clamped, single-page depth | https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/path-order-book-methods/book_offers | book_offers_limit_clamped, book_offers_no_marker_single_page | logs/run.log lines 10,12 |
| Marker loop/unterminated/duplicate/gap | REPORT.md | marker_loop_detected, unterminated_detected, duplicate_detected, gap_detected | logs/run.log lines 5-8 |

ALL_CHECKS_PASSED at logs/run.log line 14. Files: README.md REPORT.md THREAT_MODEL.md INDEX.md check_ws.py logs/run.log MANIFEST.sha256. Reproduce: python3 check_ws.py
