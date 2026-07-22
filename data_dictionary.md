# Data Dictionary

All data is synthetic source-style data created for a youth-services nonprofit reporting workflow. It does not contain real children, household, donor, partner, or program records.

## `data/program_intake_records.csv`

- `record_id`: Synthetic intake record key.
- `household_id`: Synthetic household key.
- `youth_id`: Synthetic youth key.
- `program`: Program requested or served.
- `county`: County value used for reporting validation.
- `service_area`: Regional service area.
- `referral_partner_id`: Partner ID joining to `partner_directory.csv`.
- `intake_date`: Intake record date.
- `age_band`: Youth age band.
- `eligibility_status`: Eligibility state used for impact-reporting readiness.
- `income_band`: Synthetic household income band.
- `documentation_status`: Eligibility documentation status.
- `guardian_consent`: Consent flag required for reporting readiness.
- `source_system`: Originating source.
- `record_status`: Operational status.
- `duplicate_group_key`: Key used to detect likely duplicate intake records.
- `updated_at`: Last synthetic update date.

## `data/service_events.csv`

- `service_event_id`: Synthetic service event key.
- `record_id`: Intake record associated with the service event.
- `household_id`: Synthetic household key.
- `program`: Program delivering the service.
- `service_type`: Type of assistance.
- `service_date`: Service delivery date.
- `fulfillment_status`: Fulfilled, partial, waitlisted, or cancelled.
- `units_provided`: Count of units provided.
- `estimated_in_kind_value`: Synthetic estimated value of goods or assistance.
- `source_system`: Originating source.

## `data/partner_referrals.csv`

- `referral_id`: Synthetic referral key.
- `partner_id`: Partner ID joining to `partner_directory.csv`.
- `county`: County for the referring partner.
- `service_area`: Regional service area.
- `requested_program`: Program requested by the referral.
- `referral_month`: Month of referral.
- `estimated_youth_referred`: Synthetic estimated number of referred youth.
- `status`: Referral workflow status.

## `data/donor_funded_inventory.csv`

- `allocation_id`: Synthetic allocation key.
- `program`: Program receiving the allocation.
- `funder_segment`: Synthetic funding or donation source segment.
- `received_month`: Month allocation was received.
- `allocated_units`: Units allocated.
- `used_units`: Units used.
- `estimated_value`: Synthetic estimated dollar value.
- `restricted_to_county`: County restriction used for stewardship review.

## `data/partner_directory.csv`

- `partner_id`: Synthetic partner key.
- `partner_name`: Synthetic partner name.
- `partner_type`: School district, community nonprofit, faith partner, or county agency.
- `county`: County served.
- `service_area`: Regional service area.
- `active`: Whether the partner is active.

## Generated outputs

- `analysis/outputs/data_quality_summary.csv`: Source-level quality exception counts and review rates.
- `analysis/outputs/program_readiness_summary.csv`: Program-level readiness, fulfillment, and reach measures.
- `analysis/outputs/partner_coverage_gap_matrix.csv`: Referral demand minus matched service events by service area and program.
- `analysis/outputs/donor_funded_inventory_utilization.csv`: Donor-funded utilization by program.
- `analysis/outputs/priority_data_quality_action_queue.csv`: Priority source-system cleanup actions.
- `analysis/outputs/metric_definitions_traceability.csv`: Metric definitions, owners, source tables, and refresh cadence.
