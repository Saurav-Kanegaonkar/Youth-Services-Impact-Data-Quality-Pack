# Analysis Plan

## Decision supported

Help a nonprofit program operations team decide which data quality fixes, source systems, and service-area coverage gaps should be addressed before leadership, program, board, or funder reporting.

## Stakeholders

- Leadership: needs defensible program reach and impact measures.
- Program teams: need cleanup queues and service coverage patterns.
- Partner coordinators: need regional referral demand compared with service matching.
- Development and stewardship teams: need donor-funded utilization measures tied to program delivery.

## Source tables

- Intake records for eligibility, consent, partner, youth, and program fields.
- Service events for fulfillment status and in-kind value.
- Partner referrals for demand by program and service area.
- Donor-funded inventory for restricted resource utilization.
- Partner directory for source traceability and service geography.

## EDA and validation coverage

- Row counts and table coverage across all source files.
- Required-field completeness by source system.
- Duplicate-key detection for likely intake overcount risk.
- Eligibility status review rates.
- Program-level fulfillment, waitlist, youth reach, and quality review rates.
- Partner referral demand compared with matched service events by service area.
- Donor-funded utilization by program.
- Metric definition traceability with owner and refresh cadence.

## Metric logic

Impact reporting readiness score is a transparent composite:

```text
55
+ fulfillment_rate * 22
+ (1 - quality_review_rate) * 20
+ min(unique_youth / 500, 1) * 3
```

The score is not a universal truth. It is an interviewable starting point for stakeholder calibration.

## Reproducibility

Run:

```bash
pip install -r requirements.txt
python3 scripts/generate_analysis.py
```
