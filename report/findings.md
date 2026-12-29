# CivicPulse Findings Report

The available data shows a very small initial pilot: one recorded civic issue. It is open and categorized as road damage, with no evidence yet to identify a community-wide hotspot or trend. The report also found a data-quality issue: the one open issue has a resolution timestamp.

**Reporting period:** Available database data through December 15, 2026

**Data source:** `db.sqlite3` (`pulse_issue` and `pulse_category`)

**Snapshot size:** 1 issue across 8 categories

## Executive Summary

The current database cannot support reliable conclusions about community-wide issue volume or trends. The first observed issue is open, categorized as road damage, and located in `hydrebad` as stored in the database. The data also contains a data-quality concern: the issue has a `resolved_at` timestamp but remains in `open` status.

## Methodology

The findings use direct counts and groupings from the SQLite database:

- Issue status distribution
- Issue count by category
- Issue count by creation month
- Named versus anonymous reporting
- Issue count by location
- Status and resolution timestamp consistency

The report includes exactly six charts. Percentages and averages are not presented when the base is one record or less, because they could imply more precision than the sample supports.

## Charts

### 1. Issue status distribution

```mermaid
pie showData
    title Issue status
    "Open" : 1
    "In progress" : 0
    "Resolved" : 0
    "Closed" : 0
```

**Finding:** The only issue in the snapshot is open.

### 2. Issue count by category

```mermaid
pie showData
    title Issues by category
    "Road damage" : 1
    "Drainage" : 0
    "Electricity" : 0
    "Public cleanliness" : 0
    "Traffic" : 0
    "Garbage" : 0
    "Street lights" : 0
    "Water supply" : 0
```

**Finding:** Road damage is the first and currently only recorded category.

### 3. Issue volume by month

```mermaid
xychart-beta
    title "Issues created by month"
    x-axis ["2026-12"]
    y-axis "Issue count" 0 --> 1
    bar [1]
```

**Finding:** One issue was created in December 2026. A trend cannot be established from one month.

### 4. Named versus anonymous reporters

```mermaid
pie showData
    title Reporter identity
    "Named" : 1
    "Anonymous" : 0
```

**Finding:** The observed issue includes a reporter name. This does not indicate the application's overall reporting pattern.

### 5. Issue count by location

```mermaid
pie showData
    title Issues by location
    "hydrebad" : 1
```

**Finding:** The sole issue is located at `hydrebad` as recorded. One location is insufficient to identify geographic hotspots.

### 6. Status and resolution timestamp consistency

```mermaid
pie showData
    title Resolution timestamp consistency
    "Consistent open record" : 0
    "Needs review: open with resolved_at" : 1
```

**Finding:** The issue is marked `open` but has a `resolved_at` value. The timestamp is also earlier than the issue's `created_at` timestamp, indicating a likely data-quality or application-state issue.

## Key Findings

1. **The pilot dataset has a minimum viable sample.** Only one issue is available, so category, location, monthly, and reporter comparisons are descriptive rather than predictive.
2. **Road damage is the only recorded issue category.** It should not be interpreted as the city's highest-volume issue category.
3. **The resolution workflow requires validation.** An open issue should not retain a resolution timestamp unless the status and timestamp fields are intentionally designed to be independent.

## Recommendations

1. **Add a server-side status consistency rule.** Automatically set `resolved_at` only when an issue changes to `resolved` or `closed`, and clear it when the status moves back to `open` or `in_progress`.
2. **Collect a larger, representative dataset.** Add a defined data-collection period and monitoring across all categories and locations before making resource-allocation decisions.
3. **Define and publish a baseline data-quality check.** During reporting, validate required fields, status/timestamp consistency, and date ordering; surface unresolved records for administrator review.

## Limitations

- The report uses a one-record database snapshot.
- No historical period is available for trend analysis.
- Location text is free-form and can vary by spelling or formatting.
- Reporter details are optional and may not represent all residents.
- Categories with zero issues appear in the category chart because they are configured in the application, not because the data proves they are absent in the community.
