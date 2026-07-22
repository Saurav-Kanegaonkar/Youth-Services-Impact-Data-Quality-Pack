# Project Discovery Brief

## JD pain point

A remote Data Specialist for a children's charity needs to collect, clean, maintain, analyze, and explain organizational data for leadership and program teams. The practical pain point is scattered source data: intake records, partner referrals, service fulfillment, donor-funded allocations, and legacy exports can all tell slightly different stories about beneficiaries served and program impact.

## Stakeholder workflow

Leadership needs impact measures that are credible enough for strategy conversations. Program teams need record-level cleanup direction. Partner coordinators need referral and service-area coverage signals. Development teams need donor-funded stewardship measures. A remote data specialist needs documentation and repeatable checks so staff can trust the numbers without sitting in the same office.

## Decision being supported

The pack supports a monthly decision cycle:

1. identify source systems with the highest data quality risk;
2. validate program-level readiness before external impact reporting;
3. prioritize service-area coverage reviews;
4. connect donated or grant-funded inventory to actual program demand.

## Data-generating process

The synthetic source records model five nonprofit data flows: program intake, service events, partner referrals, donor-funded inventory, and partner directory records. The generator intentionally introduces missing required fields, duplicate keys, incomplete eligibility status, waitlists, partial fulfillment, and uneven regional referral demand.

## Public/synthetic data choice

Public data is useful for understanding the nonprofit context, but real youth service, household eligibility, guardian consent, donor, and partner records are private. Synthetic source-style data is the appropriate choice here because it allows complete reproducibility and inspectable quality checks without exposing protected or sensitive records.

## Assumptions

- Program teams care about youth reach, fulfillment, waitlists, partner coverage, and donor-funded stewardship.
- Impact reporting should not publish raw reach counts before duplicate and required-field checks.
- Partner referral demand can be compared with matched service events to identify coverage gaps.
- Metric definitions must include source traceability, owner, and refresh cadence.

## Alternatives considered

A full web artifact was rejected because the JD emphasizes database maintenance, data validation, reports, documentation, and impact reporting more than front-end product delivery. A generic BI surface was also rejected because it would hide the more role-relevant work: source-style data modeling, validation checks, metric definitions, and stakeholder-ready findings. A static memo alone was too thin because the role requires hands-on data analysis.

## Selected artifact type

The selected artifact is a nonprofit youth-services data quality and impact reporting pack. It is stronger than a generic reporting surface for this JD because it demonstrates the behind-the-scenes work a Data Specialist must own: cleaning source records, maintaining metric definitions, validating data integrity, producing reproducible outputs, and translating findings for non-technical stakeholders.
