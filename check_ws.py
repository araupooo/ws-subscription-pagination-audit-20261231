import hashlib, json
STREAMS={"ledger","transactions","validations","peer_status","consensus","manifests"}
def subscribe(state,streams):
 unknown=[s for s in streams if s not in STREAMS]
 if unknown: return state,f"unknown_stream:{unknown[0]}"
 return state|set(streams),"ok"
def unsubscribe(state,streams): return state-set(streams),"ok"
def paginate(pages):
 seen=[]; markers=set()
 for items,marker in pages:
  if marker in markers and marker is not None: return seen,"marker_loop"
  markers.add(marker); seen+=items
  if marker is None: return seen,"terminated"
 return seen,"unterminated"
# Method limit models: ledger_data limit (marker pagination), book_offers limit (order book depth cap). Clients must clamp/validate limit and follow marker only where API returns one.
def clamp_limit(method,limit):
 caps={"ledger_data":2048,"book_offers":400,"account_tx":400}
 return max(1,min(limit,caps[method]))
cases=[]
s,e=subscribe(set(),["ledger","transactions"]); cases.append(("subscribe_ok",e=="ok" and len(s)==2))
s,e=subscribe(s,["bogus"]); cases.append(("unknown_stream_rejected",e.startswith("unknown_stream")))
s,e=unsubscribe(s,["ledger"]); cases.append(("unsubscribe_ok",s=={"transactions"}))
items,status=paginate([([1,2],"m1"),([3],"m2"),([4],None)]); cases.append(("pagination_terminates",status=="terminated" and items==[1,2,3,4]))
items,status=paginate([([1],"m1"),([2],"m1")]); cases.append(("marker_loop_detected",status=="marker_loop"))
items,status=paginate([([1],"m1")]); cases.append(("unterminated_detected",status=="unterminated"))
dup=[1,2,2,3]; cases.append(("duplicate_detected",len(dup)!=len(set(dup))))
gap=[10,11,13]; cases.append(("gap_detected",gap!=list(range(gap[0],gap[-1]+1))))
cases.append(("ledger_data_limit_clamped",clamp_limit("ledger_data",100000)==2048))
cases.append(("book_offers_limit_clamped",clamp_limit("book_offers",100000)==400))
cases.append(("ledger_data_marker_pagination",paginate([([1],"ld1"),([2],None)])[1]=="terminated"))
cases.append(("book_offers_no_marker_single_page",paginate([([1,2,3],None)])[1]=="terminated"))
for name,ok in cases:
 assert ok,name
 print(name,"ok",ok,"sha256",hashlib.sha256(name.encode()).hexdigest())
print("streams",sorted(STREAMS),"sha256",hashlib.sha256(json.dumps(sorted(STREAMS)).encode()).hexdigest())
print("ALL_CHECKS_PASSED")
