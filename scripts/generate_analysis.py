from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "analysis" / "outputs"
IMAGE_DIR = ROOT / "docs" / "images"


PROGRAMS = [
    "Holiday Assistance",
    "School Clothing",
    "Birthday Bags",
    "Emergency Essentials",
    "Youth Enrichment",
]
COUNTIES = ["San Bernardino", "Riverside"]
SOURCES = [
    "partner_portal",
    "staff_spreadsheet",
    "volunteer_form",
    "legacy_access",
    "donor_fulfillment_export",
]
AGE_BANDS = ["0-5", "6-10", "11-14", "15-18"]
SERVICE_TYPES = ["clothing", "toys", "school_supplies", "hygiene", "food_support", "referral"]


@dataclass
class Partner:
    partner_id: str
    partner_name: str
    partner_type: str
    county: str
    service_area: str
    active: str


def ensure_dirs() -> None:
    for directory in [DATA_DIR, OUTPUT_DIR, IMAGE_DIR]:
        directory.mkdir(parents=True, exist_ok=True)


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def build_partner_directory(rng: np.random.Generator) -> pd.DataFrame:
    service_areas = [
        "San Bernardino Metro",
        "Victor Valley",
        "Moreno Valley",
        "Riverside Metro",
        "Coachella Valley",
        "High Desert",
    ]
    partner_types = ["school_district", "community_nonprofit", "faith_partner", "county_agency"]
    rows: list[Partner] = []
    for idx in range(1, 73):
        county = rng.choice(COUNTIES, p=[0.62, 0.38])
        service_area = rng.choice(service_areas)
        active = "yes" if rng.random() > 0.08 else "no"
        rows.append(
            Partner(
                partner_id=f"P{idx:03d}",
                partner_name=f"Synthetic Partner {idx:03d}",
                partner_type=str(rng.choice(partner_types, p=[0.36, 0.34, 0.16, 0.14])),
                county=str(county),
                service_area=str(service_area),
                active=active,
            )
        )
    return pd.DataFrame([row.__dict__ for row in rows])


def build_intake_records(partners: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    start = pd.Timestamp("2025-01-01")
    partner_ids = partners["partner_id"].tolist()
    rows = []
    for idx in range(1, 1851):
        partner_id = str(rng.choice(partner_ids))
        partner = partners.loc[partners["partner_id"] == partner_id].iloc[0]
        intake_date = start + pd.Timedelta(days=int(rng.integers(0, 365)))
        program = str(rng.choice(PROGRAMS, p=[0.34, 0.22, 0.16, 0.15, 0.13]))
        source = str(rng.choice(SOURCES, p=[0.42, 0.24, 0.15, 0.12, 0.07]))
        documentation = str(rng.choice(["verified", "pending", "missing"], p=[0.72, 0.18, 0.10]))
        consent = str(rng.choice(["yes", "no", ""], p=[0.86, 0.08, 0.06]))
        income_band = str(rng.choice(["0-50% AMI", "51-80% AMI", "81-100% AMI", ""], p=[0.56, 0.28, 0.10, 0.06]))
        eligibility = "eligible" if documentation != "missing" and income_band else str(rng.choice(["review", "incomplete"]))
        household_num = int(rng.integers(1, 1150))
        youth_num = int(rng.integers(1, 2750))
        duplicate_key = f"{partner_id}-{household_num}-{program}-{intake_date.month:02d}"
        if rng.random() < 0.045:
            duplicate_key = f"DUP-{int(rng.integers(1, 60)):03d}"
        county = str(partner["county"])
        if rng.random() < 0.018:
            county = "Unknown"
        rows.append(
            {
                "record_id": f"R{idx:05d}",
                "household_id": f"H{household_num:05d}",
                "youth_id": f"Y{youth_num:05d}",
                "program": program,
                "county": county,
                "service_area": partner["service_area"],
                "referral_partner_id": partner_id,
                "intake_date": intake_date.date().isoformat(),
                "age_band": str(rng.choice(AGE_BANDS, p=[0.27, 0.34, 0.25, 0.14])),
                "eligibility_status": eligibility,
                "income_band": income_band,
                "documentation_status": documentation,
                "guardian_consent": consent,
                "source_system": source,
                "record_status": str(rng.choice(["active", "closed", "needs_review"], p=[0.76, 0.16, 0.08])),
                "duplicate_group_key": duplicate_key,
                "updated_at": (intake_date + pd.Timedelta(days=int(rng.integers(0, 45)))).date().isoformat(),
            }
        )
    return pd.DataFrame(rows)


def build_service_events(intake: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for idx in range(1, 3351):
        rec = intake.sample(1, random_state=int(rng.integers(1, 999999))).iloc[0]
        service_date = pd.Timestamp(rec["intake_date"]) + pd.Timedelta(days=int(rng.integers(0, 50)))
        status = str(rng.choice(["fulfilled", "partial", "waitlisted", "cancelled"], p=[0.72, 0.14, 0.10, 0.04]))
        units = int(rng.integers(1, 6))
        estimated_value = round(float(units * rng.uniform(18, 95)), 2)
        rows.append(
            {
                "service_event_id": f"S{idx:05d}",
                "record_id": rec["record_id"],
                "household_id": rec["household_id"],
                "program": rec["program"],
                "service_type": str(rng.choice(SERVICE_TYPES)),
                "service_date": service_date.date().isoformat(),
                "fulfillment_status": status,
                "units_provided": units if status in ["fulfilled", "partial"] else 0,
                "estimated_in_kind_value": estimated_value if status in ["fulfilled", "partial"] else 0,
                "source_system": str(rng.choice(SOURCES, p=[0.38, 0.28, 0.18, 0.10, 0.06])),
            }
        )
    return pd.DataFrame(rows)


def build_partner_referrals(partners: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for idx in range(1, 1151):
        partner = partners.sample(1, random_state=int(rng.integers(1, 999999))).iloc[0]
        rows.append(
            {
                "referral_id": f"REF{idx:05d}",
                "partner_id": partner["partner_id"],
                "county": partner["county"],
                "service_area": partner["service_area"],
                "requested_program": str(rng.choice(PROGRAMS, p=[0.34, 0.22, 0.15, 0.17, 0.12])),
                "referral_month": str(rng.choice(pd.period_range("2025-01", "2025-12", freq="M"))),
                "estimated_youth_referred": int(rng.integers(1, 28)),
                "status": str(rng.choice(["submitted", "accepted", "needs_followup", "declined"], p=[0.22, 0.62, 0.12, 0.04])),
            }
        )
    return pd.DataFrame(rows)


def build_inventory_allocations(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    funder_segments = ["individual_donor", "foundation_grant", "corporate_drive", "community_event"]
    for idx in range(1, 721):
        program = str(rng.choice(PROGRAMS, p=[0.30, 0.23, 0.15, 0.17, 0.15]))
        received = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 365)))
        allocated_units = int(rng.integers(12, 420))
        used_units = max(0, int(allocated_units * rng.uniform(0.50, 1.02)))
        rows.append(
            {
                "allocation_id": f"A{idx:04d}",
                "program": program,
                "funder_segment": str(rng.choice(funder_segments, p=[0.38, 0.25, 0.22, 0.15])),
                "received_month": str(received.to_period("M")),
                "allocated_units": allocated_units,
                "used_units": used_units,
                "estimated_value": round(float(allocated_units * rng.uniform(9, 65)), 2),
                "restricted_to_county": str(rng.choice(COUNTIES + ["Either"], p=[0.31, 0.24, 0.45])),
            }
        )
    return pd.DataFrame(rows)


def generate_source_data() -> dict[str, pd.DataFrame]:
    rng = np.random.default_rng(1952)
    partners = build_partner_directory(rng)
    intake = build_intake_records(partners, rng)
    services = build_service_events(intake, rng)
    referrals = build_partner_referrals(partners, rng)
    inventory = build_inventory_allocations(rng)
    frames = {
        "partner_directory": partners,
        "program_intake_records": intake,
        "service_events": services,
        "partner_referrals": referrals,
        "donor_funded_inventory": inventory,
    }
    for name, frame in frames.items():
        frame.to_csv(DATA_DIR / f"{name}.csv", index=False)
    return frames


def analyze(frames: dict[str, pd.DataFrame]) -> None:
    intake = frames["program_intake_records"].copy()
    services = frames["service_events"].copy()
    referrals = frames["partner_referrals"].copy()
    partners = frames["partner_directory"].copy()
    inventory = frames["donor_funded_inventory"].copy()

    intake["missing_required_fields"] = intake[
        ["income_band", "documentation_status", "guardian_consent", "county", "referral_partner_id"]
    ].eq("").sum(axis=1) + intake["county"].eq("Unknown").astype(int)
    intake["is_duplicate_key"] = intake.duplicated("duplicate_group_key", keep=False)
    intake["needs_quality_review"] = (
        (intake["missing_required_fields"] > 0)
        | intake["is_duplicate_key"]
        | intake["eligibility_status"].isin(["review", "incomplete"])
    )

    quality = (
        intake.groupby("source_system")
        .agg(
            records=("record_id", "count"),
            records_needing_review=("needs_quality_review", "sum"),
            duplicate_key_records=("is_duplicate_key", "sum"),
            missing_required_field_records=("missing_required_fields", lambda s: int((s > 0).sum())),
            incomplete_eligibility_records=("eligibility_status", lambda s: int(s.isin(["review", "incomplete"]).sum())),
        )
        .reset_index()
    )
    quality["review_rate"] = (quality["records_needing_review"] / quality["records"]).round(3)
    quality.to_csv(OUTPUT_DIR / "data_quality_summary.csv", index=False)

    service_summary = (
        services.groupby("program")
        .agg(
            service_events=("service_event_id", "count"),
            fulfilled_events=("fulfillment_status", lambda s: int((s == "fulfilled").sum())),
            partial_events=("fulfillment_status", lambda s: int((s == "partial").sum())),
            waitlisted_events=("fulfillment_status", lambda s: int((s == "waitlisted").sum())),
            in_kind_value=("estimated_in_kind_value", "sum"),
        )
        .reset_index()
    )
    intake_summary = (
        intake.groupby("program")
        .agg(
            intake_records=("record_id", "count"),
            unique_youth=("youth_id", "nunique"),
            quality_review_records=("needs_quality_review", "sum"),
            active_partners=("referral_partner_id", "nunique"),
        )
        .reset_index()
    )
    readiness = intake_summary.merge(service_summary, on="program", how="left")
    readiness["fulfillment_rate"] = (readiness["fulfilled_events"] / readiness["service_events"]).round(3)
    readiness["quality_review_rate"] = (readiness["quality_review_records"] / readiness["intake_records"]).round(3)
    readiness["impact_reporting_readiness_score"] = (
        55
        + readiness["fulfillment_rate"] * 22
        + (1 - readiness["quality_review_rate"]) * 20
        + np.minimum(readiness["unique_youth"] / 500, 1) * 3
    ).round(1)
    readiness["impact_reporting_readiness_score"] = readiness["impact_reporting_readiness_score"].clip(0, 100)
    readiness.to_csv(OUTPUT_DIR / "program_readiness_summary.csv", index=False)

    referral_pivot = referrals.pivot_table(
        index="service_area",
        columns="requested_program",
        values="estimated_youth_referred",
        aggfunc="sum",
        fill_value=0,
    )
    service_pivot = services.merge(intake[["record_id", "service_area"]], on="record_id", how="left").pivot_table(
        index="service_area",
        columns="program",
        values="service_event_id",
        aggfunc="count",
        fill_value=0,
    )
    coverage = referral_pivot.reindex(columns=PROGRAMS, fill_value=0) - service_pivot.reindex(columns=PROGRAMS, fill_value=0)
    coverage = coverage.reset_index()
    coverage.to_csv(OUTPUT_DIR / "partner_coverage_gap_matrix.csv", index=False)

    inventory_summary = (
        inventory.groupby("program")
        .agg(allocated_units=("allocated_units", "sum"), used_units=("used_units", "sum"), estimated_value=("estimated_value", "sum"))
        .reset_index()
    )
    inventory_summary["utilization_rate"] = (inventory_summary["used_units"] / inventory_summary["allocated_units"]).round(3)
    inventory_summary.to_csv(OUTPUT_DIR / "donor_funded_inventory_utilization.csv", index=False)

    action_queue = quality.sort_values(["review_rate", "records_needing_review"], ascending=False).head(5).copy()
    action_queue["recommended_action"] = [
        "Standardize export columns and block blank guardian consent values before monthly reporting.",
        "Run duplicate-group review before publishing program reach totals.",
        "Replace manual eligibility flags with a documented lookup table and owner review queue.",
        "Create a source freshness check for late arriving fulfillment records.",
        "Add partner ID validation to intake uploads before service matching.",
    ][: len(action_queue)]
    action_queue.to_csv(OUTPUT_DIR / "priority_data_quality_action_queue.csv", index=False)

    metric_definitions = pd.DataFrame(
        [
            {
                "metric_name": "Data quality review rate",
                "definition": "Intake records with missing required fields, duplicate keys, or incomplete eligibility divided by total intake records.",
                "source_tables": "program_intake_records",
                "owner": "Data Specialist",
                "refresh": "weekly",
            },
            {
                "metric_name": "Impact reporting readiness score",
                "definition": "Composite of intake quality, service fulfillment, and partner coverage by program.",
                "source_tables": "program_intake_records; service_events; partner_directory",
                "owner": "Program Operations",
                "refresh": "monthly",
            },
            {
                "metric_name": "Partner coverage gap",
                "definition": "Estimated referred youth minus matched service events by service area and requested program.",
                "source_tables": "partner_referrals; service_events; program_intake_records",
                "owner": "Program Partnerships",
                "refresh": "monthly",
            },
            {
                "metric_name": "Donor-funded utilization rate",
                "definition": "Used donated or grant-funded units divided by allocated units by program.",
                "source_tables": "donor_funded_inventory",
                "owner": "Development and Program Operations",
                "refresh": "monthly",
            },
        ]
    )
    metric_definitions.to_csv(OUTPUT_DIR / "metric_definitions_traceability.csv", index=False)

    make_images(quality, readiness, coverage)


def make_images(quality: pd.DataFrame, readiness: pd.DataFrame, coverage: pd.DataFrame) -> None:
    plt.style.use("seaborn-v0_8-whitegrid")

    fig, ax = plt.subplots(figsize=(10, 6))
    quality = quality.sort_values("review_rate", ascending=False)
    ax.barh(quality["source_system"], quality["missing_required_field_records"], label="Missing required fields", color="#c7522a")
    ax.barh(
        quality["source_system"],
        quality["duplicate_key_records"],
        left=quality["missing_required_field_records"],
        label="Duplicate key records",
        color="#e5c185",
    )
    ax.barh(
        quality["source_system"],
        quality["incomplete_eligibility_records"],
        left=quality["missing_required_field_records"] + quality["duplicate_key_records"],
        label="Incomplete eligibility",
        color="#74a892",
    )
    ax.set_title("Data quality exceptions by source system")
    ax.set_xlabel("Records flagged")
    ax.set_ylabel("")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "data_quality_exceptions_by_source.png", dpi=160)
    plt.close(fig)

    fig, ax1 = plt.subplots(figsize=(10, 6))
    readiness = readiness.sort_values("impact_reporting_readiness_score", ascending=True)
    ax1.barh(readiness["program"], readiness["impact_reporting_readiness_score"], color="#2e86ab")
    ax1.set_xlim(0, 100)
    ax1.set_xlabel("Impact reporting readiness score")
    ax1.set_title("Impact reporting readiness by program")
    for idx, value in enumerate(readiness["impact_reporting_readiness_score"]):
        ax1.text(value + 1, idx, f"{value:.1f}", va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "impact_reporting_readiness_by_program.png", dpi=160)
    plt.close(fig)

    heat = coverage.set_index("service_area")[PROGRAMS]
    fig, ax = plt.subplots(figsize=(11, 6))
    image = ax.imshow(heat.values, cmap="RdYlGn_r", aspect="auto")
    ax.set_xticks(range(len(heat.columns)), labels=heat.columns, rotation=25, ha="right")
    ax.set_yticks(range(len(heat.index)), labels=heat.index)
    ax.set_title("Partner referral demand minus matched service events")
    for y in range(heat.shape[0]):
        for x in range(heat.shape[1]):
            ax.text(x, y, int(heat.iloc[y, x]), ha="center", va="center", fontsize=8)
    cbar = fig.colorbar(image, ax=ax)
    cbar.set_label("Positive value means uncovered referral demand")
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "partner_service_coverage_gaps.png", dpi=160)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    frames = generate_source_data()
    analyze(frames)
    print("Generated synthetic source tables, analysis outputs, and evidence images.")


if __name__ == "__main__":
    main()
