# Youth Services Impact Data Quality Pack

## Motivation

Youth-services nonprofits often make leadership and program decisions from records that arrive through partner portals, staff spreadsheets, volunteer forms, legacy databases, and fulfillment exports. When those sources disagree, impact reporting can overcount youth served, hide coverage gaps, or leave staff unsure which numbers are ready for board, funder, and program conversations.

This project creates a practical data quality and impact reporting pack for a children's charity context: a way to validate source records, define traceable metrics, and turn service data into decisions about program reach, partner coverage, and donor-funded stewardship.

## What this project is

This is a reproducible nonprofit youth-services analysis pack. It includes synthetic source-style records, validation logic, SQL checks, generated evidence images, metric definitions, and executive findings for a program operations team.

The pack focuses on three operating questions:

- Which source systems create the most reporting risk?
- Which programs are most ready for leadership impact reporting?
- Where do partner referrals suggest service coverage gaps?

## Why it matters

Program leaders need trustworthy counts of beneficiaries served. Development teams need funder-ready stewardship measures. Partner and staff teams need clear queues for records that require cleanup before results are shared externally. A small nonprofit data team benefits from a lightweight, inspectable workflow that makes these issues visible without needing private youth, household, donor, or partner records.

## Data / Evidence used

The data is honest synthetic source-style data. It was generated to resemble the shapes a youth-services nonprofit might manage, while avoiding real child, household, donor, eligibility, or partner data.

Source tables:

- `program_intake_records.csv`: 1,850 intake records across five programs and five source systems.
- `service_events.csv`: 3,350 service events with fulfillment status and estimated in-kind value.
- `partner_referrals.csv`: 1,150 referral records by partner, month, service area, and requested program.
- `donor_funded_inventory.csv`: 720 donor or grant-funded allocation records.
- `partner_directory.csv`: 72 synthetic partner organizations and service areas.

Generated analysis outputs include data quality summaries, program readiness scoring, partner coverage gaps, inventory utilization, priority cleanup actions, and metric definition traceability.

## How it works

`scripts/generate_analysis.py` builds deterministic synthetic source records with a fixed seed, injects realistic quality issues, computes reporting metrics, and renders evidence images. `analysis/sql_checks.sql` provides database-style checks for intake completeness, duplicate keys, program fulfillment, partner coverage, and donor-funded utilization.

The workflow treats reporting readiness as a composite of:

- intake data quality;
- fulfillment status coverage;
- unique youth reach;
- partner coverage by program and service area.

## Outputs / Views

### Data quality exceptions by source

![Data quality exceptions by source](docs/images/data_quality_exceptions_by_source.png)

This image shows which source systems contribute the most records needing review. Volunteer forms have the highest review rate at 27.4%, while partner portal records create the largest raw cleanup queue with 198 records needing review.

### Impact reporting readiness by program

![Impact reporting readiness by program](docs/images/impact_reporting_readiness_by_program.png)

This image compares program-level readiness scores. Holiday Assistance has the highest score at 88.9 because it combines the largest youth reach with broad partner coverage, while Emergency Essentials and Youth Enrichment sit lowest at 87.5 and need more focused cleanup before external reporting.

### Partner service coverage gaps

![Partner service coverage gaps](docs/images/partner_service_coverage_gaps.png)

This image highlights service-area and program combinations where referred demand exceeds matched service events. High Desert Holiday Assistance has the largest uncovered demand signal, followed by Riverside Metro Holiday Assistance.

## What the analysis says

The generated dataset contains 7,142 source rows across five CSV files. Intake quality is the main bottleneck: 465 of 1,850 intake records need review because of missing required fields, duplicate keys, or incomplete eligibility status.

The largest operational cleanup queue is in partner portal records, with 198 records needing review. The highest review rate is in volunteer form records at 27.4%, suggesting that staff should focus both on high-volume partner portal cleanup and front-door form validation.

All five programs are reasonably close in readiness, with scores from 87.5 to 88.9. That narrow range is useful: the right decision is not to declare one program broken, but to standardize intake validation and then prioritize coverage-gap conversations by service area.

Partner coverage gaps are concentrated in Holiday Assistance demand, especially High Desert and Riverside Metro. Donor-funded utilization ranges from 75.6% to 77.5%, which is steady enough for monthly stewardship reporting but still leaves room to connect allocations more tightly to referral demand.

## Recommendations

1. Add required-field validation before intake records enter monthly reporting, especially guardian consent, income band, county, and referral partner ID.
2. Run duplicate-group checks before publishing beneficiary reach totals so leadership and funders receive defensible counts.
3. Create a monthly partner coverage review for High Desert and Riverside Metro Holiday Assistance demand.
4. Maintain a metric definition file with numerator, denominator, source table, owner, and refresh cadence for every impact measure.
5. Pair donor-funded utilization with coverage gaps so restricted resources are evaluated against unmet referral demand, not only units distributed.

## Repository structure

```text
.
├── README.md
├── STATUS.md
├── analysis
│   ├── analysis_plan.md
│   ├── executive_findings.md
│   ├── outputs
│   └── sql_checks.sql
├── data
├── data_dictionary.md
├── docs
│   └── images
├── project_discovery_brief.md
├── requirements.txt
└── scripts
    └── generate_analysis.py
```

## How to run / inspect

Create a Python environment, install dependencies, and regenerate the source data, outputs, and images:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/generate_analysis.py
```

To inspect the analysis without rerunning it, open `analysis/outputs/*.csv`, `analysis/executive_findings.md`, and the images under `docs/images/`.

## Caveats / limitations

This pack uses synthetic records and does not claim to describe Santa Claus Incorporated's internal data, operations, youth served, donor records, partner records, or program performance. The scoring weights are documented and intentionally simple so they can be debated with stakeholders. A production implementation would need privacy review, access controls, data retention rules, staff-owned metric definitions, and validation against real source systems.
