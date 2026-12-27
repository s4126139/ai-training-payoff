"""Step 5. Build the dashboard: one web page with its font, data and calculations built in."""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "src" / "assets"
OUTPUT = ROOT / "outputs" / "dashboard.html"

# Only what the page shows. Codes such as "I1" point to docs/evidence.md
GROUP_FIELDS = ["group_name", "counted_workers", "very_high_workers", "very_high_share_pct"]
ROLE_FIELDS = ["role_name", "group_name", "workers", "median_pay", "bls_ai_exposure", "growth_pct", "growth_wording"]
SOURCE_IDS = ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I9", "I10", "I11", "I12", "I13", "I14", "I15", "I16", "I17",
              "F1", "F2", "F3", "F4", "F6", "F7", "F8", "F9", "F10", "F11", "F12", "T1", "T2", "T3", "T4", "T6", "T8",
              "C1", "C2", "C3", "C4", "C5", "D1", "D2", "D3", "D4"]


def page_data(results):
    data = {key: results[key] for key in ["inputs", "base", "one_at_a_time", "time_saved_ranges", "exposure_by_growth"]}
    data["groups"] = [{field: group[field] for field in GROUP_FIELDS} for group in results["groups"]]
    data["roles"] = [{field: role[field] for field in ROLE_FIELDS} for role in results["roles"]]
    data["sources"] = {source_id: results["sources"][source_id] for source_id in SOURCE_IDS}
    data["cost_example"] = results["pilot"]["cost_example"]
    # "<\/" means the same as "</" in JSON, and stops text in the data from closing the script tag early
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")


def main():
    results = json.loads((ROOT / "outputs" / "results.json").read_text())
    # The page says these things in words. If new data changes them, rewrite the sentences first.
    paying = [case["source_id"] for case in results["one_at_a_time"] if case["back_per_dollar"] >= 1]
    assert paying == ["I16"], "The single changes that reach $1 have changed"
    parts = {
        "{{FONT}}": base64.b64encode((ASSETS / "public-sans.woff2").read_bytes()).decode(),
        "{{MODEL}}": (ASSETS / "model.js").read_text(),
        "{{DATA}}": page_data(results),
    }
    page = (ASSETS / "dashboard.html").read_text()
    for marker, content in parts.items():
        assert page.count(marker) == 1, f"The template needs exactly one {marker}"
        page = page.replace(marker, content)
    OUTPUT.write_text(page)
    print(f"Saved {OUTPUT.relative_to(ROOT)} ({len(page) / 1024:,.0f} KB)")


if __name__ == "__main__":
    main()
