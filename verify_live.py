#!/usr/bin/env python3
"""Live verifier for Evos09 Telegraph Season II Part 2 Evaluation Pool Material."""
import argparse
import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

NODE = "https://devnode.telegraphprotocol.com"


def fetch_json(url: str, timeout: int = 12):
    req = urllib.request.Request(url, headers={"User-Agent": "telegraph-s2p2-verifier/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-apis", action="store_true", help="Also live-probe public no-key truth source URLs")
    args = ap.parse_args()

    inv = json.load(open("inventory.json", encoding="utf-8"))
    wallet = inv["submitter_wallet"]
    intents = sorted({e["intent_id"] for e in inv["truth_sources"]} | {j["intent_id"] for j in inv["judgment_batches"]})

    def check_intent(intent_id: str):
        d = fetch_json(f"{NODE}/api/evalpool/submissions/mine?submitter={wallet}&intent_id={intent_id}")
        rows = d.get("rows") or []
        good = {r["row_hash"]: r["status"] for r in rows if r.get("status") in ("admitted", "eligible")}
        return intent_id, good

    found = {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        for iid, good in pool.map(check_intent, intents):
            found[iid] = good

    ts_ok = sum(1 for e in inv["truth_sources"] if e["row_hash"] in found.get(e["intent_id"], {}))
    jc_anchors_ok = sum(1 for j in inv["judgment_batches"] if j["anchor_row_hash"] in found.get(j["intent_id"], {}))
    jc_rows_ok = sum(
        sum(1 for h in j["row_hashes"] if h in found.get(j["intent_id"], {}))
        for j in inv["judgment_batches"]
    )
    jc_rows_expected = sum(len(j["row_hashes"]) for j in inv["judgment_batches"])

    print(f"Wallet: {wallet}")
    print(f"Truth sources verified admitted/eligible: {ts_ok}/{len(inv['truth_sources'])}")
    print(f"Judgment batch anchors verified:          {jc_anchors_ok}/{len(inv['judgment_batches'])}")
    if jc_rows_expected:
        print(f"Judgment individual row hashes verified:  {jc_rows_ok}/{jc_rows_expected}")

    if args.check_apis:
        def probe(e):
            u = e.get("test_url")
            if not u:
                return e["intent_id"], 0
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "telegraph-s2p2-verifier/1.0"})
                with urllib.request.urlopen(req, timeout=12) as r:
                    return e["intent_id"], r.status
            except Exception:
                return e["intent_id"], -1

        with ThreadPoolExecutor(max_workers=12) as pool:
            probes = list(pool.map(probe, inv["truth_sources"]))
        ok_apis = sum(1 for _, code in probes if 200 <= code < 300)
        print(f"Public truth-source APIs live HTTP 2xx:   {ok_apis}/{len(probes)}")

    return 0 if (ts_ok == len(inv["truth_sources"]) and jc_anchors_ok == len(inv["judgment_batches"])) else 1


if __name__ == "__main__":
    raise SystemExit(main())
