# Business Findings & Operational Recommendations

## Executive takeaway

The historical portfolio had an average guest rating of **8.40/10**, but **86,717 of 515,212 reviews (16.83%)** scored below 7. A favorable overall average can therefore mask pockets of substantial dissatisfaction.

The central opportunity is not simply to reduce the most frequent complaints. Hotel leadership should prioritize the intersection of **complaint prevalence, low-rating severity, property-level exposure, and operational controllability**, while protecting aspects of service that guests already value.

**Scope:** 1,494 properties in six European countries, August 2015–August 2017, with all markets and years selected. The 100-review minimum applies to the property ranking, not to the portfolio-wide KPIs. These are historical research findings, not assessments of current hotels.

## 1. Market and property performance

| Observation | Evidence | Business implication |
|---|---|---|
| Dissatisfaction varies by market | UK 18.3%; Italy 17.1%; France 16.3%; Netherlands 15.7%; Spain 14.0%; Austria 13.4% | The UK has the highest low-rating share, 4.9 percentage points above Austria. Prioritize market-level investigation rather than assuming uniform service performance. |
| Portfolio averages mask property-level risk | The highest-ranked eligible property recorded 65.8% low-rated reviews; the ten highest-ranked eligible properties were at or above 50.0%, using a minimum of 100 reviews. | Flag properties for review, examine the underlying feedback and investigate root causes before assigning accountability. |
| Negative review text and low ratings tell different stories | 69.5% of reviews contained negative feedback, whereas 16.83% received scores below 7. | Guests can identify improvement opportunities without being broadly dissatisfied. Monitor comments and ratings separately. |

**Recommended action:** Use the Executive Overview as a monthly exception report. Compare each property with its market, consider review counts as well as percentages, and investigate persistent outliers. Use appropriate review-volume thresholds and comparable periods; August 2015 and August 2017 are partial-year boundary months, and 2016 is the only complete calendar year in the dataset.

## 2. Service improvement priorities

Complaint prevalence is the share of *all* reviews whose negative text mentions a theme. Severity is the share of reviews mentioning that theme in negative text that are scored below 7. These are different denominators.

| Priority | Historical evidence | Recommended intervention |
|---|---|---|
| **1 — Staff and service recovery** | 10.0% of reviews mentioned staff/service in negative text. Of these, 46.1% were low-rated, compared with 16.83% across all reviews. | Audit service recovery and front-desk escalation processes. Test coaching, clear ownership for unresolved guest issues, and follow-up standards. |
| **2 — Cleanliness and maintenance** | Cleanliness had the highest low-rating severity (51.1%). Maintenance appeared in 6.0% of all reviews' negative text and was also among the highest-severity themes. | Review housekeeping quality checks, room inspections and recurring maintenance issues. Verify the condition of rooms before release and monitor repeat defects. |
| **3 — Room comfort and food/beverage** | Food/beverage was the most prevalent theme (17.3%); room comfort was second (14.2%). Food/beverage had lower low-rating severity than staff service and cleanliness. | Investigate recurring complaints by property, such as breakfast quality or room comfort. Prioritize improvements using prevalence and severity together, rather than volume alone. |
| **4 — Critical exceptions** | Billing/reservations represented 0.9% of all reviews but was among the highest-severity themes; check-in/out had 41.1% low-rating severity. | Review billing disputes and booking errors even at lower volume. Establish clear escalation for any verified safety/security issues independently of complaint frequency. |

### Protect existing strengths

Location/access was mentioned in positive text in 41.6% of all reviews, and food/beverage in 25.7%. Staff/service also ranked among the most frequently praised themes. This illustrates why interventions should be targeted: a theme can be a strength overall while still representing an important opportunity at specific properties.

## 3. Guest segment opportunities

| Segment | Historical low-rating share | Interpretation |
|---|---:|---|
| Business travelers | 24.3% | 9.1 percentage points above leisure travelers (about 1.6 times the leisure rate). |
| Leisure travelers | 15.2% | Comparison group for testing service changes. |
| Solo travelers | 21.3% | Highest low-rating share among the displayed known traveler types; 108,431 reviews provide substantial review volume. |
| Couples | 14.9% | Largest displayed traveler segment (252,005 reviews); protect this core experience. |
| Stays of 8+ nights | 20.9% | Higher low-rating share than shorter known stay categories. |

**Recommended action:** Test faster check-in/out, reliable connectivity, predictable room readiness and proactive service recovery for business guests. Trial a check-in follow-up for solo travelers and a mid-stay satisfaction check for longer stays. These are hypotheses for pilots, not proven explanations for the gap; first review the relevant theme breakdown within each segment and account for property and market mix.

Unknown stay length displayed a 50.0% low-rating share, but its review count was not established in the dashboard view. Validate the denominator and missing-tag pattern before drawing conclusions.

## 4. Proposed 30/60/90-day action plan

| When | Owner | Action | Measure of success |
|---|---|---|---|
| First 30 days | Guest Experience / BI | Establish a current-data baseline; review high-volume, high-dissatisfaction properties and classify a sample of comments independently. | Low-rating share, review volume, negative theme coverage and manually assessed classification precision. |
| Days 31–60 | Hotel Operations / Front Desk / Housekeeping | Pilot service-recovery coaching and documented room-quality checks at selected properties; test targeted business-guest improvements. | Issue resolution time, inspection pass rate, staff/service and cleanliness complaint rates, business guest low-rating share. |
| Days 61–90 | Regional Operations / BI | Compare pilot results over matched review periods and against comparable non-pilot properties if available. Expand successful interventions only where evidence supports them. | Change in low-rating share (percentage points), review volume, theme prevalence and severity, and positive feedback share. |

An **illustrative** pilot target could be a two-percentage-point absolute reduction in low-rating share from a newly measured baseline, with no deterioration in positive feedback share. Agree on a feasible target after reviewing current operations; do not treat the historical 16.83% as a live baseline or the target as a forecast. Operational metrics such as issue resolution time and room inspection pass rate require additional hotel operational data and are not measured in this review dataset.

## 5. Measurement and analytical guardrails

- Use a score below 7/10 as the operational definition of a low-rated review; it is not a direct measure of complaints, NPS, retention or revenue.
- Apply comparable time periods, report denominators, and avoid ranking properties with insufficient data.
- Negative theme coverage was **81.2%** and positive theme coverage **87.4%**. Coverage describes the share of feedback-containing reviews with at least one keyword match; it is not accuracy. Roughly 18.8% of negative feedback remains unclassified.
- Themes are multi-label and may overlap. Keyword matching can misinterpret context, negation and sentiment; a theme's relationship with ratings does not demonstrate that it caused the dissatisfaction.
- Market, property, traveler type and trip purpose differences may reflect differing guest or property mixes.
- Validate any intervention with current operational data, manually reviewed feedback, and an appropriately designed comparison. This analysis does not estimate financial impact or confirm present-day hotel performance.

## Evidence and dashboard navigation

These metrics are taken from the published dashboard's all-market, all-year view and verified against the repository's screenshots.

- [Executive Overview screenshot](../tableau/screenshots/Executive%20Overview.png)
- [Service Experience screenshot](../tableau/screenshots/Service%20Experience.png)
- [Guest Intelligence screenshot](../tableau/screenshots/Guest%20Intelligence.png)
- [Interactive Tableau Public dashboard](https://public.tableau.com/app/profile/cassandra.brown5979/viz/Hotel_Guest_Experience_Intelligence/ExecutiveOverview)
- [Data preparation and source documentation](../data/README.md)
