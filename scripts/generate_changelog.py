import json


account_id = "abc_fire_protection"

v1_path = f"outputs/accounts/{account_id}/v1/account_memo.json"
v2_path = f"outputs/accounts/{account_id}/v2/account_memo.json"

with open(v1_path) as f:
    v1 = json.load(f)

with open(v2_path) as f:
    v2 = json.load(f)

changes = []

for key in v2:
    if v1.get(key) != v2.get(key):
        changes.append({
            "field": key,
            "old": v1.get(key),
            "new": v2.get(key)
        })

changelog = {
    "account_id": account_id,
    "changes": changes
}

with open(f"outputs/accounts/{account_id}/changes.json", "w") as f:
    json.dump(changelog, f, indent=4)

print("Changelog created successfully.")