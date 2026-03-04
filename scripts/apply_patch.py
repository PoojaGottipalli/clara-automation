import json
import os
from extract_onboarding import extract_updates


def apply_patch(account_id, updates):
    v1_path = f"outputs/accounts/{account_id}/v1/account_memo.json"

    if not os.path.exists(v1_path):
        print(f"No v1 found for {account_id}, skipping.")
        return

    with open(v1_path, "r") as f:
        memo = json.load(f)

    for key, value in updates.items():
        memo[key] = value

    v2_path = f"outputs/accounts/{account_id}/v2"
    os.makedirs(v2_path, exist_ok=True)

    with open(f"{v2_path}/account_memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    print(f"v2 created for {account_id}")


if __name__ == "__main__":
    onboarding_folder = "inputs/onboarding"

    for filename in os.listdir(onboarding_folder):
        if filename.endswith(".txt"):
            account_id = filename.replace(".txt", "")

            file_path = os.path.join(onboarding_folder, filename)

            with open(file_path, "r") as f:
                transcript = f.read()

            updates = extract_updates(transcript)

            apply_patch(account_id, updates)