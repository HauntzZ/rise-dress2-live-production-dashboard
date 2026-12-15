# Production Monitoring Logic

## Daily variance

**Variance = Total Actual Output − Total Planned Output**

The dashboard's headline variance represents the full selected production date. Night-shift and morning-shift output are included in the same daily total; they are not split into separate headline variance figures.

## Cumulative actual

The input represents the latest cumulative actual output. The monitoring view compares cumulative output against the planned trajectory for elapsed working time.

## Shift classification

A line entry can be marked as night shift or morning shift. A night-shift entry may represent the full daily line output reported for the selected production date. The classification supports operational interpretation without fragmenting the daily variance KPI.

## Hourly plan trajectory

The daily plan is distributed across the configured working duration to provide an hourly reference trajectory. The dashboard visualizes plan and actual progress together.

## Important

Production calendars, working minutes, break deductions, and shift cut-off rules must be validated for the specific factory before using the logic operationally.
