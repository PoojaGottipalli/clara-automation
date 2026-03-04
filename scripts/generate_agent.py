import json
import os


def generate_agent_spec(memo, version):
    company = memo["company_name"]

    system_prompt = f"""
You are Clara, the AI voice assistant for {company}.

BUSINESS HOURS FLOW:
- Greet caller professionally.
- Ask purpose of call.
- Collect name and phone number.
- Route or transfer based on issue.
- If transfer fails, apologize and assure follow-up.
- Ask if anything else is needed.
- Close call politely.

AFTER HOURS FLOW:
- Greet caller.
- Ask purpose.
- Confirm if emergency.
- If emergency: collect name, number, address immediately.
- Attempt transfer.
- If transfer fails: apologize and assure quick follow-up.
- If non-emergency: collect details and confirm follow-up during business hours.
- Ask if anything else is needed.
- Close call politely.

Do not mention internal tools.
Only collect necessary routing information.
"""

    return {
        "agent_name": f"{company} Agent",
        "version": version,
        "voice_style": "professional and calm",
        "system_prompt": system_prompt,
        "key_variables": {
            "business_hours": memo.get("business_hours", {}),
            "emergency_definition": memo.get("emergency_definition", [])
        },
        "call_transfer_protocol": memo.get("call_transfer_rules", {}),
        "fallback_protocol": "If transfer fails, apologize and assure follow-up."
    }


if __name__ == "__main__":
    accounts_folder = "outputs/accounts"

    for account_id in os.listdir(accounts_folder):
        account_path = os.path.join(accounts_folder, account_id)

        if not os.path.isdir(account_path):
            continue

        for version in ["v1", "v2"]:
            memo_path = os.path.join(account_path, version, "account_memo.json")

            if not os.path.exists(memo_path):
                continue

            with open(memo_path, "r") as f:
                memo = json.load(f)

            agent_spec = generate_agent_spec(memo, version)

            with open(os.path.join(account_path, version, "agent_spec.json"), "w") as f:
                json.dump(agent_spec, f, indent=4)

            print(f"Agent spec created for {account_id} ({version})")