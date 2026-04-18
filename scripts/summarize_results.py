#!/usr/bin/env python3
"""
summarize_results.py

Reads the three CSVs in ../data/ and prints summary tables to stdout.
Also writes a machine-readable summary to ../data/summary.json.

Uses only the Python standard library so it runs on any Python 3.9+ install
without a pip install step.

Run from the repo root:
    python3 scripts/summarize_results.py
"""

import csv
import json
import os
from collections import defaultdict, Counter
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"


def load_csv(name):
    path = DATA_DIR / name
    if not path.exists():
        raise SystemExit(f"missing data file: {path}")
    with path.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def to_int(value, default=0):
    try:
        return int(str(value).strip())
    except (ValueError, TypeError):
        return default


def summarize_wifi(rows, visits):
    """Group wifi observations by location."""
    # visit_id -> location_code
    visit_to_loc = {v["visit_id"]: v["location_code"] for v in visits}

    per_location = defaultdict(lambda: {
        "distinct_ssids": set(),
        "security_counts": Counter(),
        "band_counts": Counter(),
        "pmf_counts": Counter(),
        "captive_portal": 0,
        "hidden_ssid": 0,
        "total_rows": 0,
    })

    for row in rows:
        loc = visit_to_loc.get(row.get("visit_id", ""))
        if loc is None:
            continue
        bucket = per_location[loc]
        bucket["distinct_ssids"].add(row.get("ssid", ""))
        bucket["security_counts"][row.get("security", "Unknown")] += 1
        bucket["band_counts"][row.get("band", "?")] += 1
        bucket["pmf_counts"][row.get("pmf", "unknown")] += 1
        if str(row.get("captive_portal_observed", "")).lower() == "true":
            bucket["captive_portal"] += 1
        if str(row.get("hidden_ssid", "")).lower() == "true":
            bucket["hidden_ssid"] += 1
        bucket["total_rows"] += 1

    # turn sets into counts for serialization
    result = {}
    for loc, data in per_location.items():
        result[loc] = {
            "distinct_ssid_count": len(data["distinct_ssids"]),
            "total_observations": data["total_rows"],
            "security_counts": dict(data["security_counts"]),
            "band_counts": dict(data["band_counts"]),
            "pmf_counts": dict(data["pmf_counts"]),
            "captive_portal_observations": data["captive_portal"],
            "hidden_ssid_observations": data["hidden_ssid"],
        }
    return result


def summarize_bluetooth(rows, visits):
    visit_to_loc = {v["visit_id"]: v["location_code"] for v in visits}
    per_location = defaultdict(lambda: {
        "by_category": Counter(),
        "identifiable_names": 0,
        "persistent_total": 0,
        "visit_count": set(),
    })

    for row in rows:
        loc = visit_to_loc.get(row.get("visit_id", ""))
        if loc is None:
            continue
        bucket = per_location[loc]
        bucket["by_category"][row.get("category", "unknown")] += to_int(row.get("count_observed"))
        bucket["identifiable_names"] += to_int(row.get("identifiable_name_count"))
        bucket["persistent_total"] += to_int(row.get("persistent_across_window"))
        bucket["visit_count"].add(row.get("visit_id", ""))

    result = {}
    for loc, data in per_location.items():
        visits_seen = max(len(data["visit_count"]), 1)
        total_advertisers = sum(data["by_category"].values())
        result[loc] = {
            "total_bluetooth_advertisers_observed": total_advertisers,
            "avg_per_visit": round(total_advertisers / visits_seen, 1),
            "by_category": dict(data["by_category"]),
            "identifiable_name_count": data["identifiable_names"],
            "persistent_across_window_count": data["persistent_total"],
            "visits_represented": visits_seen,
        }
    return result


def summarize_management(visits):
    per_location = defaultdict(lambda: {
        "visits": 0,
        "beacons": 0,
        "probe_req": 0,
        "probe_resp": 0,
        "auth": 0,
        "assoc": 0,
        "deauth_disassoc": 0,
        "probing_macs_total": 0,
        "probing_macs_randomized": 0,
    })

    for v in visits:
        loc = v.get("location_code")
        if not loc:
            continue
        b = per_location[loc]
        b["visits"] += 1
        b["beacons"] += to_int(v.get("beacons_count"))
        b["probe_req"] += to_int(v.get("probe_req_count"))
        b["probe_resp"] += to_int(v.get("probe_resp_count"))
        b["auth"] += to_int(v.get("auth_count"))
        b["assoc"] += to_int(v.get("assoc_count"))
        b["deauth_disassoc"] += to_int(v.get("deauth_disassoc_count"))
        b["probing_macs_total"] += to_int(v.get("probing_macs_total"))
        b["probing_macs_randomized"] += to_int(v.get("probing_macs_randomized"))

    result = {}
    for loc, data in per_location.items():
        total = data["probing_macs_total"]
        rand = data["probing_macs_randomized"]
        pct = round((100.0 * rand / total), 1) if total else None
        result[loc] = {
            **data,
            "probing_macs_randomized_pct": pct,
        }
    return result


def print_table(title, data):
    print(f"\n=== {title} ===")
    if not data:
        print("(no data)")
        return
    for location in sorted(data):
        print(f"\nLocation {location}:")
        for key, value in data[location].items():
            if isinstance(value, dict):
                print(f"  {key}:")
                for sub_k, sub_v in value.items():
                    print(f"    {sub_k}: {sub_v}")
            else:
                print(f"  {key}: {value}")


def main():
    visits = load_csv("visit_metadata.csv")
    wifi = load_csv("wifi_inventory.csv")
    bluetooth = load_csv("bluetooth_inventory.csv")

    wifi_summary = summarize_wifi(wifi, visits)
    bt_summary = summarize_bluetooth(bluetooth, visits)
    mgmt_summary = summarize_management(visits)

    print_table("Wi-Fi Summary by Location", wifi_summary)
    print_table("Bluetooth Summary by Location", bt_summary)
    print_table("Management / Probe Traffic by Location", mgmt_summary)

    combined = {
        "wifi": wifi_summary,
        "bluetooth": bt_summary,
        "management": mgmt_summary,
    }
    out_path = DATA_DIR / "summary.json"
    out_path.write_text(json.dumps(combined, indent=2, sort_keys=True))
    print(f"\nWrote machine-readable summary to {out_path}")


if __name__ == "__main__":
    main()
