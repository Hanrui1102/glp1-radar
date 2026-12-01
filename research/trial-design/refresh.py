"""Refresh the four registry extracts. An offline build uses the committed snapshot."""
import json
import subprocess
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent
TRIALS = {"STEP 1": "NCT03548935", "STEP 2": "NCT03552757",
          "SURMOUNT-1": "NCT04184622", "SURMOUNT-2": "NCT04657003"}
records = []
for label, nct in TRIALS.items():
    fields = "NCTId,BriefTitle,EnrollmentInfo,PrimaryOutcomeMeasure,PrimaryOutcomeTimeFrame,LocationCountry,LastUpdatePostDate,LeadSponsorName"
    url = f"https://clinicaltrials.gov/api/v2/studies/{nct}?" + urlencode({"fields": fields})
    payload = subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--location",
                                       "--retry", "2", "--max-time", "45", url])
    section = json.loads(payload)["protocolSection"]
    assert section["identificationModule"]["nctId"] == nct
    records.append({"label": label, "source": url, "protocol": section})
path = ROOT / "data" / "registry.json"
tmp = path.with_suffix(".tmp")
tmp.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
tmp.replace(path)
