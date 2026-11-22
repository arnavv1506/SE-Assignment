# Backlog and sprint simulation

## Product goal

Give transit operators and passengers reliable bus arrival estimates and crowding information, even when incoming GPS and ticketing data is incomplete, noisy, or delayed.

## Epics and stories

| ID | Epic | User story | Acceptance criteria | Points |
|---|---|---|---|---:|
| B1 | Telemetry quality | As an operator, I want invalid GPS coordinates rejected so bad fixes do not move a bus on the map. | Latitude and longitude are range checked; invalid fixes are reported with a reason. | 3 |
| B2 | Telemetry quality | As a maintainer, I want duplicate and out-of-order fixes identified so downstream estimates use a coherent timeline. | Equal event IDs are deduplicated; older timestamps are flagged. | 5 |
| B3 | ETA | As a passenger, I want an ETA based on valid bus position and route distance. | ETA is returned in minutes; missing or nonpositive speed produces an explicit unavailable result. | 5 |
| B4 | Crowd estimate | As a dispatcher, I want a crowd level from onboard passenger count and vehicle capacity. | Counts below capacity are classified; over-capacity counts are surfaced rather than silently clipped. | 3 |
| B5 | Observability | As an operator, I want rejected-record counts by reason. | Validation outcomes can be tallied by reason for a reporting window. | 3 |
| B6 | API | As an integrator, I want a documented response shape for ETA and crowd level. | Example response includes route, timestamp, ETA status, and crowd status. | 2 |

## Sprint plan

Illustrative one-week sprint, capacity 13 points:

- Sprint goal: validate telemetry and produce a basic ETA and crowd estimate.
- Selected: B1 (3), B3 (5), B4 (3), B6 (2) = 13 points.
- Not selected: B2 and B5 remain prioritized for a later sprint.

## Illustrative burndown

| Day | Ideal remaining | Actual remaining |
|---:|---:|---:|
| 0 | 13 | 13 |
| 1 | 11 | 13 |
| 2 | 9 | 10 |
| 3 | 7 | 8 |
| 4 | 5 | 6 |
| 5 | 3 | 3 |
| 6 | 1 | 2 |
| 7 | 0 | 0 |

These values are sample data for drawing a burndown chart. Replace them with actual daily progress during the Jira simulation.

## Reflection prompts

1. Which story had the largest estimation uncertainty, and why?
2. What changed when work was blocked by invalid or missing telemetry?
3. What would you change in the next sprint based on the burndown?
