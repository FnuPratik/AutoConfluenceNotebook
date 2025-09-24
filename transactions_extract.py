import json
import pandas as pd

json_path = "wcpolicynbsample.json"   # change this to your file path

with open(json_path, "r") as f:
    data = json.load(f)

def v(x, default=None):
    if isinstance(x, dict) and "newValue" in x:
        return x.get("newValue", default)
    return x if x is not None else default

txns = data.get("transactions", []) or []
rows = []

core_keys = [
    "transactionId", "type", "effectiveDate", "entryDate", "description",
    "writtenPremium", "annualPremium",
    "delta_manualPremium", "delta_experienceRatingAdj", "delta_scheduleRatingAdj",
    "delta_taxesAndSurcharges", "delta_writtenPremium", "delta_annualPremium",
    "audit_billOrCredit", "unearnedReturnPremium", "taxesAndSurchargesReturn",
    "commission_basis", "commission_ratePct", "commission_amount", "commission_chargeback",
    "commission_split_agency", "commission_split_producer",
]

dynamic_prefixes = ("premiumDetail_", "locations_", "audited_", "scheduleRating_")

for t in txns:
    row = {}
    for k in core_keys:
        if k in t:
            row[k] = v(t[k])
    for k, val in t.items():
        if k.startswith(dynamic_prefixes):
            row[k] = v(val)
    row.setdefault("transactionId", v(t.get("transactionId")))
    row.setdefault("type", v(t.get("type")))
    row.setdefault("effectiveDate", v(t.get("effectiveDate")))
    row.setdefault("entryDate", v(t.get("entryDate")))
    rows.append(row)

df = pd.DataFrame(rows).fillna(pd.NA)

id_cols = ["transactionId", "type", "effectiveDate", "entryDate", "description"]
core_cols = [c for c in core_keys if c not in id_cols]
dyn_cols = sorted([c for c in df.columns if c not in id_cols + core_cols])

df = df[id_cols + core_cols + dyn_cols]

# print(df.to_string(index=False))

# --- SAVE TO CSV ---
df.to_csv("transactions.csv", index=False)
print("✅ Saved transactions data to transactions.csv")
