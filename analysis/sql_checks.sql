-- Reproducible SQL checks for a nonprofit youth-services impact reporting pack.
-- The statements are written for SQLite-compatible staging tables loaded from the CSV files.

-- 1. Intake records missing required impact-reporting fields.
SELECT
  source_system,
  COUNT(*) AS intake_records,
  SUM(CASE
    WHEN income_band = ''
      OR documentation_status = ''
      OR guardian_consent = ''
      OR county = 'Unknown'
      OR referral_partner_id = ''
    THEN 1 ELSE 0 END) AS missing_required_field_records
FROM program_intake_records
GROUP BY source_system
ORDER BY missing_required_field_records DESC;

-- 2. Duplicate household-youth-program intake keys that can inflate reach.
SELECT
  duplicate_group_key,
  COUNT(*) AS duplicate_records,
  COUNT(DISTINCT record_id) AS distinct_records
FROM program_intake_records
GROUP BY duplicate_group_key
HAVING COUNT(*) > 1
ORDER BY duplicate_records DESC;

-- 3. Program fulfillment and waitlist rates for leadership reporting.
SELECT
  program,
  COUNT(*) AS service_events,
  SUM(CASE WHEN fulfillment_status = 'fulfilled' THEN 1 ELSE 0 END) AS fulfilled_events,
  SUM(CASE WHEN fulfillment_status = 'waitlisted' THEN 1 ELSE 0 END) AS waitlisted_events,
  ROUND(1.0 * SUM(CASE WHEN fulfillment_status = 'fulfilled' THEN 1 ELSE 0 END) / COUNT(*), 3) AS fulfillment_rate
FROM service_events
GROUP BY program
ORDER BY fulfillment_rate ASC;

-- 4. Partner service-area coverage gaps.
WITH referral_demand AS (
  SELECT service_area, requested_program AS program, SUM(estimated_youth_referred) AS referred_youth
  FROM partner_referrals
  GROUP BY service_area, requested_program
),
matched_services AS (
  SELECT i.service_area, s.program, COUNT(*) AS matched_service_events
  FROM service_events s
  JOIN program_intake_records i ON s.record_id = i.record_id
  GROUP BY i.service_area, s.program
)
SELECT
  r.service_area,
  r.program,
  r.referred_youth,
  COALESCE(m.matched_service_events, 0) AS matched_service_events,
  r.referred_youth - COALESCE(m.matched_service_events, 0) AS coverage_gap
FROM referral_demand r
LEFT JOIN matched_services m
  ON r.service_area = m.service_area
 AND r.program = m.program
ORDER BY coverage_gap DESC;

-- 5. Donor-funded utilization by program for stewardship reporting.
SELECT
  program,
  SUM(allocated_units) AS allocated_units,
  SUM(used_units) AS used_units,
  ROUND(1.0 * SUM(used_units) / SUM(allocated_units), 3) AS utilization_rate,
  ROUND(SUM(estimated_value), 2) AS estimated_value
FROM donor_funded_inventory
GROUP BY program
ORDER BY utilization_rate ASC;
