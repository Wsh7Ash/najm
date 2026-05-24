# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `satellites`
- `ground_stations`
- `passes`
- `telemetry_packets`
- `captures`
- `imagery_products`
- `users`
- `roles`

Seed fixture keys:

- `satellites`
- `ground_stations`
- `telemetry`
- `raster`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.
