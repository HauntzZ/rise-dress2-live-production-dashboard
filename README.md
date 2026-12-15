# RISE — Real-Time Sewing Production Dashboard

RISE is a live production-monitoring dashboard concept for industrial sewing operations. It turns daily line plans and cumulative production reporting into a clear operational view for Industrial Engineering (IE), production teams, and shop-floor displays.

> Portfolio note: this repository contains a sanitized application source snapshot. It is not connected to any live production database by default. Configure your own Supabase project before running it.

## Project Background

Sewing production teams need a timely view of line performance against the daily plan. Manual consolidation can delay visibility of output gaps, line status, and production trends. RISE was designed to make those indicators easier to monitor from a master input page and a dedicated TV display.

## Objectives

- Provide a real-time overview of sewing line performance.
- Compare daily planned output with cumulative actual output.
- Make production variance visible and consistent across shifts.
- Support line-level monitoring and TV display mode.
- Reduce manual consolidation and improve the speed of operational decisions.

## Key Features

- **Live line overview** — active production lines, output status, and achievement at a glance.
- **Plan vs. actual KPIs** — daily plan, actual output, achievement, and variance.
- **Production trend visualization** — actual output against the planned trajectory with a live progress marker.
- **Cumulative actual input** — output is entered as a cumulative figure rather than separate hourly transactions.
- **Shift classification** — line entries can be classified as night or morning shift.
- **TV mode** — a simplified, auto-refreshing display intended for a production-floor monitor (query parameter: mode=tv).
- **Role-aware access** — Supabase Auth metadata is used to distinguish authorized input roles.
- **Responsive layout** — dashboard layout adapts to common desktop and TV screen sizes.

## Production Monitoring Logic

**Variance = Total Actual Output − Total Planned Output**

The dashboard uses the total for the selected production date. Night-shift and morning-shift output are included in the same daily total; they are not presented as separate variance KPIs.

For cumulative reporting, the user enters the latest cumulative actual output. The application compares that value with the planned output trajectory for the elapsed working time. A night-shift entry can represent the full line output reported for that production date.

## Technology Stack

- HTML, CSS, and vanilla JavaScript
- Supabase JavaScript client
- Supabase Auth and Database
- Vercel (deployment platform)

## Repository Structure

- `source/` — sanitized application source, stored in ordered parts to accommodate source transfer limits.
- `scripts/assemble-source.py` — rebuilds the complete `index.html`.
- `config.example.js` — example runtime configuration.
- `docs/` — project, architecture, and production-logic documentation.

## Rebuild the application source

After cloning the repository, run:

    python3 scripts/assemble-source.py

This creates `index.html` from the ordered source parts.

## Run Locally

1. Rebuild `index.html` using the command above.
2. Create your own Supabase project and configure the required tables, policies, and authentication users.
3. Copy `config.example.js` to `config.js`.
4. Replace the placeholders in `config.js` with your Supabase project URL, publishable/anon key, and username-to-email mapping.
5. Serve the repository with a local static web server:

    python3 -m http.server 8080

6. Open `http://localhost:8080`. Add `?mode=tv` to view the TV display mode.

**Important:** `config.js` is excluded by `.gitignore`. Never place a Supabase service-role key, database password, or other privileged secret in browser-side code. Browser applications should use only a publishable/anon key and rely on correctly configured Row Level Security (RLS) policies.

## My Contribution

This project reflects an Industrial Engineering approach to production digitalization, including:

- Translating shop-floor reporting needs into dashboard requirements.
- Defining daily plan, cumulative output, shift, and variance rules.
- Structuring line-level performance indicators for operational review.
- Designing a visual monitoring flow for IE input and production-floor TV display.
- Iterating the interface based on practical production feedback.

## Future Development

- Add automated data-quality checks and audit history.
- Expand trend analysis and historical performance views.
- Add configurable working calendars and production parameters.
- Add automated alerts for critical line performance gaps.
- Build a documented database schema and deployment pipeline.

## Disclaimer

This is an independent portfolio presentation of a production-monitoring application concept. Do not use real company production data, personal login details, or internal credentials in a public repository. Database schema, RLS policies, and deployment configuration must be reviewed before connecting a live environment.
