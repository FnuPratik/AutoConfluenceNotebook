import json
import pandas as pd

json_path = "wcpolicynbsample.json"   # change this to your file path

with open(json_path, "r") as f:
    data = json.load(f)

def v(x, default=None):
    if isinstance(x, dict) and "newValue" in x:
        return x.get("newValue", default)
    return x if x is not None else default

ins = data.get("insured", {})
ind = ins.get("industryCode", {})
addr = ins.get("mailingAddress", {})
contacts = ins.get("contacts", {})

row = {
    "legalName": v(ins.get("legalName")),
    "dba": v(ins.get("dba")),
    "entityType": v(ins.get("entityType")),
    "fein": v(ins.get("fein")),
    "industrySystem": v(ind.get("system")),
    "industryCode": v(ind.get("code")),
    "industryDesc": v(ind.get("description")),
    "primaryName": v(contacts.get("primary_name")),
    "primaryTitle": v(contacts.get("primary_title")),
    "primaryEmail": v(contacts.get("primary_email")),
    "primaryPhone": v(contacts.get("primary_phone")),
    "billingName": v(contacts.get("billing_name")),
    "billingEmail": v(contacts.get("billing_email")),
    "mail_line1": v(addr.get("line1")),
    "mail_city": v(addr.get("city")),
    "mail_state": v(addr.get("state")),
    "mail_postalCode": v(addr.get("postalCode")),
    "mail_country": v(addr.get("country")),
}

df = pd.DataFrame([row])
# print(df.to_string(index=False))

# --- SAVE TO CSV ---
df.to_csv("insured.csv", index=False)
print("✅ Saved insured data to insured.csv")