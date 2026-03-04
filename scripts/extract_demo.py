import json
import os
import re


def extract_company_name(text):
    match = re.search(r"Company name is (.+?)\.", text)
    return match.group(1) if match else ""


def generate_account_id(company_name):
    return company_name.lower().replace(" ", "_")


def process_demo_file(file_path):
    with open(file_path, "r") as f:
        transcript = f.read()

    company_name = extract_company_name(transcript)
    if not company_name:
        print(f"Skipping {file_path}, company name missing.")
        return

    account_id = generate_account_id(company_name)

    memo = {
        "account_id": account_id,
        "company_name": company_name,
        "business_hours": {},
        "office_address": "",
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": {},
        "non_emergency_routing_rules": {},
        "call_transfer_rules": {},
        "integration_constraints": [],
        "after_hours_flow_summary": "",
        "office_hours_flow_summary": "",
        "questions_or_unknowns": [],
        "notes": "Generated from demo transcript"
    }

    output_path = f"outputs/accounts/{account_id}/v1"
    os.makedirs(output_path, exist_ok=True)

    with open(f"{output_path}/account_memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    print(f"v1 created for {account_id}")


if __name__ == "__main__":
    demo_folder = "inputs/demo"

    for filename in os.listdir(demo_folder):
        if filename.endswith(".txt"):
            process_demo_file(os.path.join(demo_folder, filename))