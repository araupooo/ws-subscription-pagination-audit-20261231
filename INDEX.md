# Claim-to-Evidence Index

| Claim | Source | Script case | Log |
|---|---|---|---|
| Subscribe/unsubscribe lifecycle | xrpl.org subscribe docs | subscribe_ok, unsubscribe_ok | logs/run.log |
| Unknown stream rejected | REPORT.md | unknown_stream_rejected | logs/run.log |
| Marker pagination terminates | xrpl.org account_tx/ledger_data | pagination_terminates | logs/run.log |
| Marker loop/unterminated detected | REPORT.md | marker_loop_detected, unterminated_detected | logs/run.log |
| Duplicate/gap detected | REPORT.md | duplicate_detected, gap_detected | logs/run.log |

Files: README.md REPORT.md THREAT_MODEL.md INDEX.md check_ws.py logs/run.log MANIFEST.sha256
Reproduce: python3 check_ws.py
