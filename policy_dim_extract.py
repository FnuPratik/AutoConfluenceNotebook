import json
import pandas as pd

# --- INPUT: path to your JSON file ---
json_path = "wcpolicynbsample.json"   # change this to your file path

with open(json_path, "r") as f:
    data = json.load(f)

def v(x, default=None):
    """Return newValue if present, else value as-is."""
    if isinstance(x, dict) and "newValue" in x:
        return x.get("newValue", default)
    return x if x is not None else default

p = data.get("policy", {})
exp_mod = p.get("experienceMod", {})
sched = p.get("scheduleRating", {})
limits = p.get("limits", {})
carrier = p.get("carrier", {})

row = {
    "policyNumber": v(p.get("policyNumber")),
    "carrierName": v(carrier.get("name")),
    "carrierNaic": v(carrier.get("naic")),
    "lineOfBusiness": v(p.get("lineOfBusiness")),
    "status": v(p.get("status")),
    "effectiveDate": v(p.get("effectiveDate")),
    "expirationDate": v(p.get("expirationDate")),
    "termType": v(p.get("termType")),
    "governingLawState": v(p.get("governingLawState")),
    "ncciRiskId": v(p.get("ncciRiskId")),
    "experienceMod": v(exp_mod.get("modValue")),
    "expModEffDate": v(exp_mod.get("effectiveDate")),
    "ratingOrg": v(exp_mod.get("ratingOrg")),
    "scheduleOverallAdjPct": v(sched.get("overallAdjustmentPct")),
    "limit_BI_AccEachAcc": v(limits.get("bodilyInjuryByAccidentEachAccident")),
    "limit_BI_DiseasePolicy": v(limits.get("bodilyInjuryByDiseasePolicyLimit")),
    "limit_BI_DiseaseEachEmp": v(limits.get("bodilyInjuryByDiseaseEachEmployee")),
}

df = pd.DataFrame([row])
# print(df.to_string(index=False))

# --- SAVE TO CSV ---
df.to_csv("policy_dimension.csv", index=False)
print("✅ Saved policy dimension data to policy_dimension.csv")
