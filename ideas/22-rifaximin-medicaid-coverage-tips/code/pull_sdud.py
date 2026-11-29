"""Pull Xifaxan (rifaximin) utilization from CMS Medicaid State Drug
Utilization Data (SDUD) via the data.medicaid.gov DKAN datastore API.

Datasets (uuid): 2023 d890d3a9-6b00-43fd-8b31-fcba4c8e2909
                 2024 61729e5a-7aa8-448c-8903-ba3e0cd0ea3c
                 2025 158a1baa-5506-400a-8ec3-97756f0b0536 (partial year)
Filter syntax that actually works on this endpoint:
  conditions[0][property]=product_name&conditions[0][value]=%XIFAXAN%&conditions[0][operator]=like
(filter[field][value]=... is silently ignored - do not use it.)
State 'XX' aggregates small-cell suppressed states; utilization_type splits
fee-for-service (FFSU) vs managed care (MCOU).
"""
import json, urllib.request, urllib.parse, collections

UUIDS = {"2023": "d890d3a9-6b00-43fd-8b31-fcba4c8e2909",
         "2024": "61729e5a-7aa8-448c-8903-ba3e0cd0ea3c",
         "2025": "158a1baa-5506-400a-8ec3-97756f0b0536"}

def pull(uuid):
    base = f"https://data.medicaid.gov/api/1/datastore/query/{uuid}/0"
    rows = []
    for off in range(0, 60000, 5000):
        params = {"conditions[0][property]": "product_name",
                  "conditions[0][value]": "%XIFAXAN%",
                  "conditions[0][operator]": "like",
                  "limit": 5000, "offset": off}
        url = base + "?" + urllib.parse.urlencode(params)
        page = json.load(urllib.request.urlopen(url))["results"]
        rows += page
        if len(page) < 5000: break
    by_state = collections.defaultdict(lambda: [0.0, 0.0, 0.0])
    for r in rows:
        s = by_state[r["state"]]
        s[0] += float(r["number_of_prescriptions"] or 0)
        s[1] += float(r["total_amount_reimbursed"] or 0)
        s[2] += float(r["medicaid_amount_reimbursed"] or 0)
    return {"n_rows": len(rows),
            "total_rx": sum(v[0] for v in by_state.values()),
            "total_usd": sum(v[1] for v in by_state.values()),
            "medicaid_usd": sum(v[2] for v in by_state.values()),
            "by_state": dict(by_state)}

if __name__ == "__main__":
    for year, uuid in UUIDS.items():
        out = pull(uuid)
        json.dump(out, open(f"medicaid_xifaxan_{year}.json", "w"))
        print(year, int(out["total_rx"]), f"${out['total_usd']/1e6:.1f}M")
