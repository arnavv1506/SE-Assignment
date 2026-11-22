# Component model and architecture decision

## Context

The system receives GPS fixes and ticketing or passenger-count events. Inputs can be delayed, duplicated, malformed, or out of order. The system must validate these events before deriving ETAs and crowd levels.

## Components

| Component | Responsibility |
|---|---|
| Telemetry Ingest API | Accept GPS and passenger-count events; attach receipt metadata. |
| Validation and Ordering | Validate coordinates, timestamps and counts; deduplicate and order accepted events. |
| Vehicle State Store | Keep the latest accepted state per bus and route. |
| ETA Service | Combine route distance and validated movement data to estimate arrival time. |
| Crowd Estimator | Compare current passenger count with vehicle capacity and return a crowd category. |
| Transit API | Return ETA and crowd status to client applications. |
| Operator Dashboard | Show fleet state, data quality alerts and service estimates. |

## Architecture choice: modular client-server

A modular client-server design suits the project because clients need a shared, current view of fleet state, while validation and estimation rules should live in one controlled service. Modules keep ingestion, validation, storage and estimation responsibilities distinct and make the core rules testable without a live map client.

A message queue can be introduced between ingestion and validation if event volume or intermittent downstream availability requires buffering. It is an extension point rather than an assumed implementation detail.

## Quality considerations

- **Reliability:** malformed events are rejected with a reason; one bad event should not crash the processing path.
- **Timeliness:** timestamps and stale-data age are carried to the API so clients can distinguish fresh and delayed estimates.
- **Scalability:** ingestion and estimation can be replicated independently if load grows.
- **Security:** authenticated producers and clients, input size limits, and protected passenger data are required before deployment.
- **Testability:** validation and estimation rules are pure modules with boundary and property-based tests.

## Data flow

1. GPS and passenger-count producers submit events.
2. Ingestion records the received event.
3. Validation checks shape, ranges, timestamps and duplicate identifiers.
4. Accepted events update vehicle state.
5. ETA and crowd services derive estimates from current state.
6. The API returns values with event time and freshness metadata.

## Trade-offs

A single modular service is simpler to build and deploy for a student project than a fleet of microservices. Strong module boundaries preserve a path to split high-load components later. Persistent storage, queue choice and authentication should be decided from actual deployment constraints.
