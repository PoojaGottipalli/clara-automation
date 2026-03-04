# Clara Answers Automation Pipeline

## Overview

This project implements a zero-cost automation pipeline that converts:

Demo Call Transcript → Preliminary Agent (v1)  
Onboarding Transcript → Updated Agent (v2)

The system extracts structured operational rules from transcripts and generates production-ready Retell agent configurations with proper version control.

---

## Architecture

Demo Transcript (inputs/demo/)
        ↓
extract_demo.py
        ↓
outputs/accounts/<account_id>/v1/account_memo.json
        ↓
generate_agent.py
        ↓
v1/agent_spec.json

Onboarding Transcript (inputs/onboarding/)
        ↓
apply_patch.py
        ↓
outputs/accounts/<account_id>/v2/account_memo.json
        ↓
generate_agent.py
        ↓
v2/agent_spec.json
        ↓
generate_changelog.py
        ↓
changes.json

---

## Folder Structure
clara-automation/
│
├── inputs/
│ ├── demo/
│ └── onboarding/
│
├── scripts/
│ ├── extract_demo.py
│ ├── extract_onboarding.py
│ ├── apply_patch.py
│ ├── generate_agent.py
│ └── generate_changelog.py
│
├── outputs/
│ └── accounts/
│ └── <account_id>/
│ ├── v1/
│ ├── v2/
│ └── changes.json
│
├── workflows/
└── README.md


---

## How To Run

### 1. Generate v1 from demo transcripts
python scripts/extract_demo.py


### 2. Apply onboarding updates (creates v2)
python scripts/apply_patch.py


### 3. Generate agent specs (v1 and v2)
python scripts/generate_agent.py


### 4. Generate changelog
python scripts/generate_changelog.py


---

## Versioning Strategy

- v1 is generated strictly from demo transcript.
- v2 is created only by applying onboarding updates.
- v1 is never overwritten.
- Changes between versions are logged in `changes.json`.

---

## Idempotency

- Scripts skip missing accounts safely.
- Re-running scripts does not corrupt data.
- v2 generation requires existing v1.

---

## Design Decisions

- No hallucinated data.
- Unknown fields are flagged.
- Filename-based account matching ensures deterministic mapping.
- Batch processing supported.

---

## Limitations

- Extraction logic uses rule-based regex.
- Does not handle highly unstructured transcripts.
- Does not integrate directly with Retell API (outputs Retell-ready JSON spec).

---

## Future Improvements

- NLP-based entity extraction.
- UI dashboard for account monitoring.
- Automated diff visualization.
- Direct Retell API integration.