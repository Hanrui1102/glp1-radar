"""Build the database and Markdown tables offline from the bundled registry extracts."""
import json
import sqlite3
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def build():
    records = json.loads((ROOT / "data/registry.json").read_text())
    report = ["# Trial design results", "", "Source: bundled ClinicalTrials.gov registry extracts."]
    with tempfile.TemporaryDirectory(dir=ROOT) as work:
        path = Path(work) / "trials.sqlite"
        db = sqlite3.connect(path)
        try:
            db.execute("PRAGMA foreign_keys = ON")
            db.executescript((ROOT / "schema.sql").read_text())
            for row in records:
                p = row["protocol"]
                ident = p["identificationModule"]
                nct = ident["nctId"]
                enrollment = p["designModule"]["enrollmentInfo"]
                sponsor = p["sponsorCollaboratorsModule"]["leadSponsor"]["name"]
                updated = p["statusModule"]["lastUpdatePostDateStruct"]["date"]
                db.execute("INSERT INTO trial VALUES (?, ?, ?, ?, ?, ?, ?)",
                           (nct, row["label"], ident["briefTitle"], sponsor,
                            enrollment["count"], enrollment["type"], updated))
                countries = {site["country"] for site in p["contactsLocationsModule"]["locations"] if site.get("country")}
                db.executemany("INSERT INTO trial_country VALUES (?, ?)",
                               [(nct, c) for c in sorted(countries)])
                for i, outcome in enumerate(p["outcomesModule"]["primaryOutcomes"], 1):
                    db.execute("INSERT INTO primary_outcome VALUES (?, ?, ?, ?)",
                               (nct, i, outcome["measure"], outcome.get("timeFrame")))
            db.commit()
            for block in (ROOT / "analysis.sql").read_text().strip().split("\n\n"):
                question, query = block.split("\n", 1)
                cursor = db.execute(query)
                headings = [field[0] for field in cursor.description]
                report.extend(["", "## " + question.removeprefix("-- "), "",
                               " | ".join(headings), " | ".join(["---"] * len(headings))])
                for result in cursor:
                    report.append(" | ".join(str(v).replace("|", "&#124;") for v in result))
        finally:
            db.close()
        path.replace(ROOT / "trials.sqlite")
    (ROOT / "results.md").write_text("\n".join(report) + "\n")

if __name__ == "__main__":
    build()
